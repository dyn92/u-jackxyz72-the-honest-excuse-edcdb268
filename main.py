import os
from pathlib import Path

# Final polish: one honest line, under the 280-character limit.
# The joke lands because the estimate was right all along --
# only the four days of avoidance were the real delay.
LINE = (
    "Sorry it's late: I called it a 40-minute job, "
    "spent four days dreading it, then finished it in exactly 40 minutes."
)


def main():
    assert "\n" not in LINE and len(LINE) <= 280
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
