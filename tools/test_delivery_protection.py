#!/usr/bin/env python3
"""Offline regression suite for issue #98 — the protective restore replaying
pre-apply copies of the files the tweak pass delivered.

On an encrypted prepared backup the tweaks cannot be injected into the backup
(a plaintext row fails the device-side decrypt with MBErrorDomain/205), so they
ride the Phase 2 sparse pass and the protective restore (Phase 3) runs AFTER
them. The backup was captured before that pass, so its own row for e.g.
``DatabaseDomain/com.apple.xpc.launchd/disabled.plist`` holds the pre-apply
state; replaying it through the preference retention rule undid the daemons
change while the apply still reported success.

``clean_backup_for_restore(live_paths=...)`` now drops exactly those rows from
the restore copy and reports the outcome through ``outcome`` so the apply
summary can separate "backup restored" from "tweaks verified". This suite
asserts:

1. plain manifests: the delivered path's row is dropped, neighbours are kept;
2. the outcome dict names what was protected and what the backup did not carry;
3. encrypted manifests (no password): pruning is skipped and the outcome says
   so, which is what turns the apply summary into an "unverified" report;
4. encrypted manifests with a password: the same keep-callback drops the
   delivered row (the encrypted prune path shares ``_keep_protective_entry``).

Run: ``python tools/test_delivery_protection.py``
"""

import hashlib
import os
import plistlib
import sqlite3
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from pymobiledevice3.services.mobilebackup2 import Mobilebackup2Service

import src.restore.protective as protective
from src.restore.protective import clean_backup_for_restore

UDID = "00008101-DELIVERYTEST"
PASS = 0


def check(name, cond):
    global PASS
    assert cond, f"FAILED: {name}"
    PASS += 1
    print(f"  ok: {name}")


def make_device_dir(root: Path, rows) -> Path:
    device_dir = root / UDID
    device_dir.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(device_dir / "Manifest.db"))
    conn.execute("CREATE TABLE IF NOT EXISTS Files (fileID TEXT PRIMARY KEY, "
                 "domain TEXT, relativePath TEXT, flags INTEGER, file BLOB)")
    for domain, rel, payload, *rest in rows:
        flags = rest[0] if rest else 1
        file_id = hashlib.sha1(f"{domain}-{rel}".encode()).hexdigest()
        if payload is not None:
            pdir = device_dir / file_id[:2]
            pdir.mkdir(parents=True, exist_ok=True)
            (pdir / file_id).write_bytes(payload)
        conn.execute("INSERT OR REPLACE INTO Files VALUES (?, ?, ?, ?, NULL)",
                     (file_id, domain, rel, flags))
    conn.commit()
    conn.close()
    for name, content in (("Status.plist", b"s"),
                          ("Manifest.plist", plistlib.dumps({"IsEncrypted": False})),
                          ("Info.plist", b"i")):
        (device_dir / name).write_bytes(content)
    return device_dir


def rows_in(device_dir: Path):
    conn = sqlite3.connect(str(device_dir / "Manifest.db"))
    try:
        return {(domain, rel) for domain, rel in
                conn.execute("SELECT domain, relativePath FROM Files")}
    finally:
        conn.close()


DISABLED = ("DatabaseDomain", "com.apple.xpc.launchd/disabled.plist")
DISABLED_DIR = ("DatabaseDomain", "com.apple.xpc.launchd")
SPRINGBOARD_PREF = ("HomeDomain", "Library/Preferences/com.apple.springboard.plist")
MANAGED_MIRROR = ("ManagedPreferencesDomain", "mobile/com.apple.springboard.plist")
BYSTANDER = ("HomeDomain", "Library/Preferences/IconState.plist")

ROWS = [
    (DISABLED[0], DISABLED[1], plistlib.dumps({"thermalmonitord": False})),
    (DISABLED_DIR[0], DISABLED_DIR[1], None, 2),
    (SPRINGBOARD_PREF[0], SPRINGBOARD_PREF[1], plistlib.dumps({"X": 1})),
    (MANAGED_MIRROR[0], MANAGED_MIRROR[1], plistlib.dumps({"X": 1})),
    (BYSTANDER[0], BYSTANDER[1], plistlib.dumps({"Y": 2})),
]


class _Row:
    """Minimal stand-in for a manifest backup_file in the prune callback."""

    def __init__(self, domain, relative_path):
        self.domain = domain
        self.relative_path = relative_path


def fake_prune(cls, device_dir, keep, password=""):
    """Simulate the device-side decrypted prune: apply the callback to rows."""
    conn = sqlite3.connect(str(Path(device_dir) / "Manifest.db"))
    try:
        rows = conn.execute("SELECT fileID, domain, relativePath FROM Files").fetchall()
        allowed = set()
        for file_id, domain, rel in rows:
            if keep(_Row(domain, rel)):
                allowed.add(file_id)
            else:
                conn.execute("DELETE FROM Files WHERE fileID = ?", (file_id,))
        conn.commit()
        return allowed
    finally:
        conn.close()


def main() -> int:
    tmp = Path(tempfile.mkdtemp(prefix="gn_delivery_test_"))
    delivered = {DISABLED, SPRINGBOARD_PREF, MANAGED_MIRROR}

    print("== plain manifest: pre-apply copies of delivered tweak files are held out ==")
    device = make_device_dir(tmp / "plain", ROWS)
    outcome = {}
    clean_backup_for_restore(tmp / "plain", UDID, live_paths=delivered, outcome=outcome)
    kept = rows_in(device)
    check("delivered daemons plist row dropped", DISABLED not in kept)
    check("delivered springboard preference row dropped", SPRINGBOARD_PREF not in kept)
    check("delivered managed mirror row dropped", MANAGED_MIRROR not in kept)
    check("distant preference baseline still kept", BYSTANDER in kept)
    check("parent directory row still kept", DISABLED_DIR in kept)
    check("outcome reports the protected paths",
          f"{DISABLED[0]}/{DISABLED[1]}" in outcome.get("protected", ()))
    check("outcome reports no unverified reason", not outcome.get("reason"))

    print("== a delivered path the backup never carried is reported as absent ==")
    device = make_device_dir(tmp / "absent", ROWS)
    outcome = {}
    clean_backup_for_restore(tmp / "absent", UDID,
                             live_paths=delivered | {("HomeDomain",
                                                      "Library/Preferences/com.apple.new.plist")},
                             outcome=outcome)
    check("absent path listed",
          "HomeDomain/Library/Preferences/com.apple.new.plist" in outcome.get("absent", ()))
    check("no reason for an absent path", not outcome.get("reason"))

    print("== no live_paths: unchanged keep-set behaviour ==")
    device = make_device_dir(tmp / "nodelivery", ROWS)
    outcome = {}
    clean_backup_for_restore(tmp / "nodelivery", UDID, outcome=outcome)
    kept = rows_in(device)
    check("daemons plist kept without live_paths", DISABLED in kept)
    check("empty outcome without live_paths", not outcome.get("protected"))

    print("== encrypted manifest without a password: reported unverified ==")
    original_enc = protective._is_encrypted_backup
    try:
        protective._is_encrypted_backup = lambda device_dir: True
        make_device_dir(tmp / "enc_nopw", ROWS)
        outcome = {}
        clean_backup_for_restore(tmp / "enc_nopw", UDID, live_paths=delivered,
                                 outcome=outcome)
        check("unverified reason recorded", bool(outcome.get("reason")))
        check("reason mentions the missing password",
              "password" in outcome.get("reason", ""))
    finally:
        protective._is_encrypted_backup = original_enc

    print("== encrypted manifest with a password: the delivered rows are held out ==")
    original_prune = Mobilebackup2Service.prune_backup_manifest
    try:
        protective._is_encrypted_backup = lambda device_dir: True
        Mobilebackup2Service.prune_backup_manifest = classmethod(fake_prune)
        device = make_device_dir(tmp / "enc_pw", ROWS)
        outcome = {}
        clean_backup_for_restore(tmp / "enc_pw", UDID, live_paths=delivered,
                                 manifest_password="pw", outcome=outcome)
        kept = rows_in(device)
        check("encrypted: delivered daemons row dropped", DISABLED not in kept)
        check("encrypted: delivered mirror row dropped", MANAGED_MIRROR not in kept)
        check("encrypted: bystander kept", BYSTANDER in kept)
        check("encrypted: outcome lists protected path",
              f"{DISABLED[0]}/{DISABLED[1]}" in outcome.get("protected", ()))
        check("encrypted: no unverified reason", not outcome.get("reason"))
    finally:
        protective._is_encrypted_backup = original_enc
        Mobilebackup2Service.prune_backup_manifest = original_prune

    print(f"\nAll {PASS} checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
