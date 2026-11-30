from pathlib import Path

TEXT = "The 2 a.m. email waits till morning; the sleep you trade for it never returns."

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(TEXT, encoding="utf-8")
