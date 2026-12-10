#!/usr/bin/env python3
from pathlib import Path
import argparse

ROOT = Path(__file__).resolve().parents[1]
MODULES = sorted((ROOT / "css").glob("*.css"))

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="dist/nocturne-residence.shikimori.css")
    parser.add_argument("--public-base", default="https://raw.githubusercontent.com/darkgnom2002-sudo/profile/nocturne-rebuild")
    args = parser.parse_args()
    parts = ["/* Nocturne Residence — generated file. Edit css/*.css and rebuild. */", "@media { }"]
    for path in MODULES:
        parts.append(f"\n/* ===== {path.name} ===== */\n")
        content = path.read_text(encoding="utf-8")
        if path.name == "00-tokens.css":
            content = content.replace('url("../assets/background/residence-wallpaper.jpg")',
                f'url("{args.public_base}/assets/background/residence-wallpaper.jpg")')
        parts.append(content)
    output = ROOT / args.output
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("\n".join(parts) + "\n", encoding="utf-8")
    print(f"Built {output.relative_to(ROOT)} from {len(MODULES)} modules")

if __name__ == "__main__":
    main()
