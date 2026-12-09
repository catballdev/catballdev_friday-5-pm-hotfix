"""Write the repository's bundled commit subject to the grading output."""

import os
from pathlib import Path


def _output_directory():
    """Return the configured destination, or the required default."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


# Anchor the input to this file so grading works from any current directory.
line_path = Path(__file__).resolve().parent / "line.txt"
output_dir = _output_directory()
output_dir.mkdir(parents=True, exist_ok=True)
entry_path = output_dir / "entry.txt"
entry_path.write_text(line_path.read_text(encoding="utf-8"), encoding="utf-8")
# Set the artifact's mode explicitly so the process umask cannot restrict it.
entry_path.chmod(0o644)
