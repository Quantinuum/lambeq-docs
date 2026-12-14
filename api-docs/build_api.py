#!/usr/bin/env python
"""Extract the lambeq API reference (``reference/api.json``) for docs-build.

The extractor (``apidoc``) ships with ``@quantinuum/docs-build``, whose
``docs-build`` CLI puts it on ``PYTHONPATH`` before running this script.

Usage: run ``docs-build`` from the repo root, or by hand from this directory::

    PYTHONPATH=<documentation-ui>/docs-build/apidoc uv run python build_api.py
"""
import os

try:
    from apidoc import build
except ImportError as exc:
    raise SystemExit(
        "apidoc not found: run via `docs-build`, or put "
        "<documentation-ui>/docs-build/apidoc on PYTHONPATH."
    ) from exc

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    build()
