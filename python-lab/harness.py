"""Run one student file with tight resource limits.

The parent process writes the file, sets the working directory, and passes
the file path as the only argument. This process never reads a shell command.
"""

import resource
import runpy
import sys
from pathlib import Path


def _limit(kind, value):
    try:
        resource.setrlimit(kind, (value, value))
    except (ValueError, OSError):
        return


def main():
    if len(sys.argv) != 2:
        sys.stderr.write("The runner needs the path of one Python file.\n")
        return 2

    scratch = Path.cwd().resolve()
    target = Path(sys.argv[1]).resolve()
    if scratch != target.parent:
        sys.stderr.write("Refusing to run a file outside the scratch directory.\n")
        return 2

    _limit(resource.RLIMIT_CPU, 2)
    _limit(resource.RLIMIT_AS, 256 * 1024 * 1024)
    _limit(resource.RLIMIT_FSIZE, 1024 * 1024)
    _limit(resource.RLIMIT_NOFILE, 32)

    sys.argv = [str(target)]
    runpy.run_path(str(target), run_name="__main__")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except SystemExit:
        raise
    except BaseException as exc:
        sys.stderr.write(f"{type(exc).__name__}: {exc}\n")
        raise SystemExit(1)
