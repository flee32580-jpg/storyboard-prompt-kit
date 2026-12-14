"""Command-line interface: one idea in, a reference-locked prompt pack out."""

from __future__ import annotations

import argparse
import sys

from .core import build_storyboard, recovery_playbook
from .presets import GENRES, TOOL_PRESETS


def _print_genres(language: str) -> None:
    zh = language == "zh"
    for key, preset in GENRES.items():
        name = preset["name_zh" if zh else "name_en"]
        print(f"{key:12s} {name}")
        hooks = preset["hooks_zh" if zh else "hooks_en"]
        for hook in hooks:
            print(f"             - {hook}")


def _print_tools() -> None:
    for key, preset in TOOL_PRESETS.items():
        print(f"{key:10s} {preset['name']} (individually tested: {preset['tested']})")


def _print_recovery(language: str) -> None:
    for entry in recovery_playbook(language):
        print(f"## {entry['failure']}\n{entry['fix']}\n")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="storyboard-prompt-kit",
        description=(
            "Turn one idea into a reference-locked storyboard prompt pack: "
            "per-shot generation prompts (no director meta-language), four "
            "locks repeated every shot, character/scene reference prompts, "
            "QA checklist and validation warnings."
        ),
    )
    parser.add_argument("idea", nargs="?", default="",
                        help="The scene or story idea, in one sentence")
    parser.add_argument("--seconds", type=float, default=30, help="Total length (default 30)")
    parser.add_argument("--shot-seconds", type=float, default=10,
                        help="Max seconds per shot (max 10)")
    parser.add_argument("--style", default="realistic live-action")
    parser.add_argument("--aspect", default="9:16")
    parser.add_argument("--character", default="",
                        help="Character lock: age, hair, facial hair, glasses, signature detail")
    parser.add_argument("--wardrobe", default="",
                        help="Wardrobe lock: colour + garment + one detail")
    parser.add_argument("--scene", default="", help="Scene lock: place + light")
    parser.add_argument("--prop", default="",
                        help="Prop lock: the key object, and what it is not")
    parser.add_argument("--action", action="append", dest="actions", metavar="TEXT",
                        help="Action for one shot; repeat once per shot, in order")
    parser.add_argument("--dialogue", action="append", dest="dialogues", metavar="TEXT",
                        help="Dialogue line for one shot; repeat in shot order")
    parser.add_argument("--subtitle", action="append", dest="subtitles", metavar="TEXT",
                        help="Subtitle text for one shot (defaults to the dialogue)")
    parser.add_argument("--reference-image", default="",
                        help="Path to the character reference image to attach to every shot")
    parser.add_argument("--scene-reference-image", default="",
                        help="Path to the scene reference image")
    parser.add_argument("--tool", choices=sorted(TOOL_PRESETS), default="generic",
                        help="Target tool preset (generic guidance, not individually tested)")
    parser.add_argument("--genre", choices=sorted(GENRES), default="",
                        help="Genre template; at 6 shots it supplies an editable action skeleton")
    parser.add_argument("--language", choices=["en", "zh"], default="en")
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    parser.add_argument("--output", default="", help="Write to this file instead of stdout")
    parser.add_argument("--strict", action="store_true",
                        help="Exit non-zero if validation warnings are present")
    parser.add_argument("--list-genres", action="store_true",
                        help="List genre templates and their opening hooks, then exit")
    parser.add_argument("--list-tools", action="store_true",
                        help="List tool presets, then exit")
    parser.add_argument("--recovery", action="store_true",
                        help="Print the failure-recovery playbook, then exit")
    args = parser.parse_args(argv)

    if args.list_genres:
        _print_genres(args.language)
        return 0
    if args.list_tools:
        _print_tools()
        return 0
    if args.recovery:
        _print_recovery(args.language)
        return 0
    if not args.idea.strip():
        parser.error("idea is required (or use --list-genres / --list-tools / --recovery)")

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
            wardrobe_lock=args.wardrobe,
            prop_lock=args.prop,
            dialogues=args.dialogues,
            subtitles=args.subtitles,
            reference_image=args.reference_image,
            scene_reference_image=args.scene_reference_image,
            tool=args.tool,
            genre=args.genre,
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
    for warning in board.warnings:
        print(f"warning: {warning}", file=sys.stderr)
    if args.strict and board.warnings:
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
