"""Helpers for compiling LaTeX reports with pdflatex."""

import shutil
import subprocess
from pathlib import Path

REPORT_DIR = Path(__file__).resolve().parent


def compile_latex(tex_path, runs=1, clean=True):
    """Compile ``tex_path`` in its own directory.

    Returns the PDF path on success, otherwise None (with a message explaining
    why). Images referenced by the .tex are resolved relative to its folder.
    """
    tex_path = Path(tex_path).resolve()
    exe = shutil.which("pdflatex")
    if exe is None:
        print("pdflatex not found - skipping PDF build. Install TeX Live "
              "(e.g. `sudo apt install texlive-latex-recommended texlive-latex-extra`). "
              f"The LaTeX source is at {tex_path}")
        return None

    for _ in range(runs):
        result = subprocess.run(
            [exe, "-interaction=nonstopmode", "-halt-on-error", tex_path.name],
            cwd=tex_path.parent, capture_output=True, text=True,
        )
        if result.returncode != 0:
            print(f"pdflatex failed for {tex_path}:")
            print("\n".join(result.stdout.splitlines()[-20:]))
            return None

    if clean:
        for ext in (".aux", ".log", ".out", ".toc"):
            tex_path.with_suffix(ext).unlink(missing_ok=True)
    return tex_path.with_suffix(".pdf")
