"""Compatibility entry for the corrected off-diagonal meson shell calculation.

The earlier parametric and mixing estimates are linked from cw_offdiag_meson.md.
"""
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"calculations"))
    from meson_shell import main
    main()
