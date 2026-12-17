from pathlib import Path

CONFESSION_PARTS = (
    "I die mid-finale at 12:04 because you've said 'one more episode' ",
    "six times since 9:30, and Mrs Chen's baby monitor ",
    "starts my telenovela at 12:05.",
)
LINE = "".join(CONFESSION_PARTS)
assert LINE.startswith("I die mid-finale at 12:04")
assert LINE.endswith("starts my telenovela at 12:05.")
assert 1 <= len(LINE) <= 280

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(LINE, encoding="utf-8")
