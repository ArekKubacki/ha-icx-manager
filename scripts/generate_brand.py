"""Render local HA integration brand icons at native and @2x resolutions."""

from pathlib import Path

import cairosvg

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "assets" / "icx-manager-icon.svg"
DEST = ROOT / "custom_components" / "icx_manager" / "brand"


def main() -> None:
    DEST.mkdir(parents=True, exist_ok=True)
    for filename, dimension in (("icon.png", 256), ("icon@2x.png", 512)):
        target = DEST / filename
        cairosvg.svg2png(
            url=str(SOURCE),
            write_to=str(target),
            output_width=dimension,
            output_height=dimension,
        )
        print(f"Generated {target.relative_to(ROOT)} ({dimension}x{dimension})")


if __name__ == "__main__":
    main()
