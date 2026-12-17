"""Assemble selected Markdown rules without changing an existing file."""
import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]


def build(names):
    modules = {path.stem: path for path in (ROOT / "modules").glob("*.md")}
    chosen = sorted(set(names))
    unknown = set(chosen) - modules.keys()
    if unknown:
        raise ValueError(f"Unknown module(s): {', '.join(sorted(unknown))}. "
                         f"Available: {', '.join(sorted(modules))}")
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    parts = ["# Engineering Playbook",
             f"Version {version} · {' + '.join(['core', *chosen])}"]
    for path in [ROOT / "core" / "base.md", *(modules[name] for name in chosen)]:
        content = path.read_text(encoding="utf-8").strip()
        if not content.startswith("## "):
            raise ValueError(f"Missing section heading: {path.name}")
        parts.append(content)
    return "\n\n".join(parts) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("modules", nargs="*", help="Module names. Core is always included.")
    parser.add_argument("--out", type=Path, help="New file. Default: stdout.")
    args = parser.parse_args()
    try:
        data = build(args.modules).encode("utf-8")
        if args.out is None:
            sys.stdout.buffer.write(data)
        else:
            args.out.parent.mkdir(parents=True, exist_ok=True)
            with args.out.open("xb") as target:
                target.write(data)
    except FileExistsError:
        parser.error("Destination exists. Choose a new path and compare versions.")
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
