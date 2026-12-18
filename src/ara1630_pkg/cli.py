"""CLI for ARA 1630."""
import json
import sys

from .core import VERB, analyze, chart_svg, demo_text
from .server import serve


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    lang, rest, i = "en", [], 0
    while i < len(args):
        if args[i] == "--lang" and i + 1 < len(args):
            lang = args[i + 1]
            i += 2
        else:
            rest.append(args[i])
            i += 1
    if not rest:
        print("Usage: ara1630 [demo|samples <file.json>|grafico [path]|serve|--version] [--lang en|pt|es]")
        return 0
    cmd = rest[0]
    if cmd in ("--version", "version"):
        print("ara1630 1.0.0")
    elif cmd == "demo":
        sys.stdout.write(demo_text(lang))
    elif cmd in (VERB, "analyze"):
        if len(rest) < 2:
            print("missing file", file=sys.stderr)
            return 2
        try:
            with open(rest[1], encoding="utf-8") as f:
                res = analyze(json.load(f))
        except (OSError, ValueError) as e:
            print(e, file=sys.stderr)
            return 1
        print(json.dumps(res, indent=2, ensure_ascii=False))
    elif cmd == "grafico":
        if len(rest) > 1 and rest[1] != "-":
            with open(rest[1], "w", encoding="utf-8") as f:
                f.write(chart_svg())
        else:
            sys.stdout.write(chart_svg())
    elif cmd == "serve":
        serve()
    else:
        print("Usage: ara1630 [demo|samples <file.json>|grafico [path]|serve|--version] [--lang en|pt|es]")
        return 2
    return 0
