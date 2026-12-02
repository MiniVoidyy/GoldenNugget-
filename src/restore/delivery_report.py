"""Record of whether an apply's tweaks survived the protective data restore.

Why this exists
---------------
On an encrypted prepared backup the tweak files cannot be injected into the
backup (a plaintext row fails the device-side decrypt with MBErrorDomain/205),
so they ride the Phase 2 sparse pass and the protective restore (Phase 3) runs
AFTER them. The backup is taken before the tweak pass, so its own copy of
``/var/db/com.apple.xpc.launchd/disabled.plist`` (and every other preference
file the tweak writes) holds the PRE-APPLY state: replaying it undid the change
while the apply still reported success (issue #98).

``clean_backup_for_restore(live_paths=...)`` now drops exactly those rows from
the restore copy, so Phase 3 cannot hand the old settings back. This module
carries the outcome of that decision to the caller, which keeps "the backup was
restored" and "the tweaks are still in place" as separate statements: when the
restore copy could not be checked (e.g. an encrypted manifest without a
password), the apply says so instead of implying the tweaks were verified.
"""

from contextvars import ContextVar
from dataclasses import dataclass, field


@dataclass
class ApplyDeliveryReport:
    # Paths ("Domain/relative/path") this apply delivered that were dropped from
    # the restore copy — Phase 3 provably cannot replay their pre-apply state.
    protected: list[str] = field(default_factory=list)
    # Delivered paths the backup never carried, so there is nothing to replay.
    absent: list[str] = field(default_factory=list)
    # Why the protection could not be applied (empty when it was).
    unverified: str = ""


apply_delivery_report = ContextVar("apply_delivery_report", default=None)
