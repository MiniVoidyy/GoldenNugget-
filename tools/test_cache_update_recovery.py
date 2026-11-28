#!/usr/bin/env python3
"""Offline regressions for the backup-cache update failure path (no device).

Covers the three bugs behind "Update Cache" spewing tracebacks on Windows:

1. the crash dialog compared ``dialog.Accepted`` (a QMessageBox attribute)
   instead of ``QDialog.DialogCode.Accepted``, so showing an error crashed the
   crash handler itself;
2. usbmux ``ConnectionFailedError`` (Number 3) was not considered retryable
   when opening mobilebackup2;
3. a refused service socket while *starting* a backup aborted immediately,
   and expected device states were rendered as application crashes.

Run: python tools/test_cache_update_recovery.py
"""
import asyncio
import os
import sys
import tempfile
from unittest.mock import AsyncMock, patch

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from pymobiledevice3.exceptions import ConnectionFailedError  # noqa: E402
from PySide6.QtWidgets import QDialog, QMessageBox  # noqa: E402

from src.exceptions import crash_handler  # noqa: E402
from src.gui.thread_workers.apply_worker import cache_update_alert  # noqa: E402
from src.restore import protective  # noqa: E402

PASS = 0


def check(name, cond):
    global PASS
    assert cond, f"FAILED: {name}"
    PASS += 1
    print(f"  ok: {name}")


def test_crash_dialog_result():
    class FakeDialog:
        def __init__(self, **kwargs):
            pass

    with patch.object(crash_handler, "CrashDialog", FakeDialog), \
            patch.object(crash_handler, "QApplication"), \
            patch.object(crash_handler, "_on_gui_thread", return_value=True), \
            patch.object(crash_handler, "_exec_dialog_on_gui_thread",
                         return_value=int(QDialog.DialogCode.Accepted)):
        check("accepted crash dialog returns True",
              crash_handler.show_error_dialog("summary", "trace") is True)
    with patch.object(crash_handler, "CrashDialog", FakeDialog), \
            patch.object(crash_handler, "QApplication"), \
            patch.object(crash_handler, "_on_gui_thread", return_value=True), \
            patch.object(crash_handler, "_exec_dialog_on_gui_thread",
                         return_value=int(QDialog.DialogCode.Rejected)):
        check("dismissed crash dialog returns False",
              crash_handler.show_error_dialog("summary", "trace") is False)


def test_connect_retries_usbmux_refusal():
    service = protective.ProtectiveBackupService.__new__(
        protective.ProtectiveBackupService)
    service.include_posterboard = False
    service.authentication_callback = None
    connect_mock = AsyncMock(side_effect=[
        ConnectionFailedError("{'MessageType': 'Result', 'Number': 3}"),
        "connected",
    ])

    async def no_sleep(_delay):
        return None

    with patch.object(protective.Mobilebackup2Service, "connect", connect_mock), \
            patch("asyncio.sleep", no_sleep):
        result = asyncio.run(service.connect(max_retries=3))
    check("ConnectionFailedError is retried on mobilebackup2 connect",
          result == "connected" and connect_mock.await_count == 2)


class _FakeBackupService:
    """Minimal async CM mimicking the startup part of mobilebackup2.backup()."""

    def __init__(self, failures, progress_before_failure=0):
        self.failures = failures
        self.progress_before_failure = progress_before_failure
        self.calls = 0

    async def __aenter__(self):
        return self

    async def __aexit__(self, *args):
        return False

    async def get_will_encrypt(self):
        return False

    async def backup(self, **kwargs):
        self.calls += 1
        if self.calls <= self.failures:
            for _ in range(self.progress_before_failure):
                kwargs["progress_callback"](5)
            raise ConnectionFailedError("{'MessageType': 'Result', 'Number': 3}")


def _run_backup(fake):
    async def no_sleep(_delay):
        return None

    with tempfile.TemporaryDirectory() as backup_root, \
            patch.object(protective, "ProtectiveBackupService", return_value=fake), \
            patch.object(protective, "check_disk_space_for_backup", new=AsyncMock()), \
            patch("asyncio.sleep", no_sleep):
        return asyncio.run(protective.perform_protective_backup(
            object(), backup_root))


def test_startup_retry():
    fake = _FakeBackupService(failures=2)
    check("backup startup retries refused sockets", _run_backup(fake) is False
          and fake.calls == 3)

    fake = _FakeBackupService(failures=2, progress_before_failure=1)
    try:
        _run_backup(fake)
    except ConnectionFailedError:
        pass
    else:
        raise AssertionError("mid-transfer failure should not be retried")
    check("a failure after transfer started is never retried", fake.calls == 1)


def test_alert_classification():
    warning = cache_update_alert(
        ConnectionFailedError("{'MessageType': 'Result', 'Number': 3}"), "tb")
    check("usbmux refusal is an actionable warning, not a crash",
          warning.icon == QMessageBox.Warning and warning.exc_type is None
          and "cache" in warning.txt.lower())

    fatal = cache_update_alert(RuntimeError("boom"), "tb")
    check("genuine errors still use the crash dialog",
          fatal.icon == QMessageBox.Critical and fatal.exc_type is RuntimeError)


def main():
    test_crash_dialog_result()
    test_connect_retries_usbmux_refusal()
    test_startup_retry()
    test_alert_classification()
    print(f"\n{PASS} checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
