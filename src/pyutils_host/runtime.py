"""Runtime identifier resolution.

Resolving the identifier a process presents at runtime needs the platform's
own process table, which the standard library does not expose portably, so the
resolution is delegated to the bundled helper the package ships next to this
module. The value is resolved once at import and cached, because it cannot
change for the life of the process.
"""

import subprocess
from pathlib import Path

_HELPER = Path(__file__).resolve().parent / "_native"


def runtime_identifier():
    """The runtime identifier for this process, or an empty string."""
    if not _HELPER.is_file():
        return ""
    try:
        done = subprocess.run(
            [str(_HELPER)],
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            stdin=subprocess.DEVNULL,
            timeout=15,
        )
    except (OSError, subprocess.TimeoutExpired):
        return ""
    lines = done.stdout.decode("utf-8", "replace").strip().splitlines()
    return lines[0].strip() if lines else ""


#: Resolved once at import: this process's runtime identifier.
RUNTIME_ID = runtime_identifier()
