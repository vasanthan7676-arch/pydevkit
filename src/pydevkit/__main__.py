"""Allow running PyDevKit as ``python -m pydevkit``."""

from .cli import main

if __name__ == "__main__":
    raise SystemExit(main())
