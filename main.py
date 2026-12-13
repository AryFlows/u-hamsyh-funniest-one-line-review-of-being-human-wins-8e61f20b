import os
from pathlib import Path

LINE = "Would be five stars, but my tongue has lived between my teeth for years and still gets bitten like the new roommate. ★★★★☆"

def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
