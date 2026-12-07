"""airprog: the deterministic core of the agentic aircraft program.

Everything in here is plain, reviewable Python. Agents call it; they never
redo its arithmetic themselves.
"""

from pathlib import Path

#: Root of the program (the directory holding requirements/, params/, ...).
PROGRAM_ROOT = Path(__file__).resolve().parents[2]
