"""Command-line interface: one idea in, a storyboard out."""

from __future__ import annotations

import argparse
import sys

from .core import build_storyboard


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="storyboard-prompt-kit",
        description="Turn one idea into 10-second storyboard shots and copy-ready video prompts.",
    )
    parser.add_argument("idea", help="The scene or story idea, in one sentence")
    parser.add_argument("--seconds", type=float, default=30, help="Total length (default 30)")
    parser.add_argument("--shot-seconds", type=float, default=10, help="Max seconds per shot (max 10)")
    parser.add_argument("--style", default="realistic live-action")
    parser.add_argument("--aspect", default="9:16")
    parser.add_argument("--character", default="", help="Character lock repeated in every shot")
    parser.add_argument("--scene", default="", help="Scene lock repeated in every shot")
    parser.add_argument(
        "--action",
        action="append",
        dest="actions",
        metavar="TEXT",
        help="Action for one shot; repeat once per shot, in order",
    )
    parser.add_argument("--language", choices=["en", "zh"], default="en")
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    parser.add_argument("--output", default="", help="Write to this file instead of stdout")
    args = parser.parse_args(argv)

    try:
        board = build_storyboard(
            idea=args.idea,
            total_seconds=args.seconds,
            shot_seconds=args.shot_seconds,
            style=args.style,
            aspect_ratio=args.aspect,
            character_lock=args.character,
            scene_lock=args.scene,
            language=args.language,
            actions=args.actions,
        )
    except ValueError as exc:
        parser.error(str(exc))

    text = board.to_json() + "\n" if args.format == "json" else board.to_markdown()
    if args.output:
        with open(args.output, "w", encoding="utf-8") as fh:
            fh.write(text)
        print(f"Wrote {len(board.shots)} shots to {args.output}", file=sys.stderr)
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
