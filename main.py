import os
from pathlib import Path


ENTRY = (
    "I resolved to quit sugar; at 12:07 a.m. I ate frosting from the tub, "
    "saying my self-control deserved a farewell party."
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
