import json
import unittest

from storyboard_prompt_kit import (
    GENRES,
    TOOL_PRESETS,
    beat_sequence,
    build_storyboard,
    recovery_playbook,
)
from storyboard_prompt_kit.cli import main as cli_main

FULL_LOCKS = dict(
    character_lock="man in his late 40s, short gray-streaked hair, clean-shaven, round glasses",
    wardrobe_lock="dark green work apron over a dark red shirt",
    scene_lock="crowded night-market repair stall, hanging warm bulbs, glass counter",
    prop_lock="one cracked brass pocket watch, not a wristwatch",
)


def full_board(**overrides):
    kwargs = dict(
        total_seconds=60,
        style="cinematic comic-drama, warm neon night market",
        actions=[f"Action number {i} happens clearly" for i in range(1, 7)],
        reference_image="reference/repairman.png",
        **FULL_LOCKS,
    )
    kwargs.update(overrides)
    return build_storyboard("A repairman fixes a backwards watch", **kwargs)


class BeatSequenceTests(unittest.TestCase):
    def test_known_sequences(self):
        self.assertEqual(beat_sequence(1), ["hook"])
        self.assertEqual(beat_sequence(3), ["hook", "turn", "payoff"])
        self.assertEqual(
            beat_sequence(6),
            ["hook", "setup", "turn", "build", "climax", "payoff"],
        )

    def test_fifth_shot_of_six_is_climax_not_setup(self):
        # Regression: v0.1 cycled middle beats and put Setup at shot 5 of 6.
        self.assertEqual(beat_sequence(6)[4], "climax")

    def test_sequences_are_sane_for_many_counts(self):
        order = ["hook", "setup", "inciting", "turn", "midpoint", "build",
                 "complication", "escalation", "climax", "payoff"]
        for count in range(1, 25):
            seq = beat_sequence(count)
            self.assertEqual(len(seq), count)
            self.assertEqual(seq[0], "hook")
            if count >= 2:
                self.assertEqual(seq[-1], "payoff")
            if count == 4 or count >= 6:
                self.assertEqual(seq[-2], "climax")
            indices = [order.index(b) for b in seq]
            self.assertEqual(indices, sorted(indices), f"count={count}: {seq}")
            if "turn" in seq and "setup" in seq:
                self.assertLess(seq.index("setup"), seq.index("turn"))


class CompilerTests(unittest.TestCase):
    def test_splits_into_ten_second_shots(self):
        board = build_storyboard("A clerk lets AI draft his weekly report", total_seconds=30)
        self.assertEqual([s.duration_seconds for s in board.shots], [10, 10, 10])
        self.assertEqual(board.shots[0].beat, "Hook")
        self.assertEqual(board.shots[-1].beat, "Payoff")

    def test_last_shot_takes_the_remainder(self):
        board = build_storyboard("A night train crosses a coal valley", total_seconds=25)
        self.assertEqual([s.duration_seconds for s in board.shots], [10, 10, 5])

    def test_shot_length_is_capped_at_ten_seconds(self):
        with self.assertRaises(ValueError):
            build_storyboard("Anything", shot_seconds=15)

    def test_empty_idea_is_rejected(self):
        with self.assertRaises(ValueError):
            build_storyboard("   ")

    def test_no_director_meta_language_in_prompts(self):
        board = full_board()
        for shot in board.shots:
            lowered = shot.prompt.lower()
            self.assertNotIn("beat:", lowered)
            self.assertNotIn("hook —", lowered)
            self.assertNotIn("director", lowered)
            self.assertNotIn(shot.direction, shot.prompt)

    def test_night_scene_has_no_natural_light(self):
        board = full_board()
        for shot in board.shots:
            self.assertNotIn("natural light", shot.prompt.lower())
            self.assertIn("night lighting", shot.prompt)

    def test_four_locks_repeated_in_every_prompt(self):
        board = full_board()
        for shot in board.shots:
            self.assertIn("clean-shaven, round glasses", shot.prompt)
            self.assertIn("dark green work apron", shot.prompt)
            self.assertIn("night-market repair stall", shot.prompt)
            self.assertIn("cracked brass pocket watch, not a wristwatch", shot.prompt)
            self.assertIn("9:16", shot.prompt)

    def test_per_shot_actions_replace_the_whole_idea(self):
        board = build_storyboard(
            "A clerk lets AI draft his weekly report",
            total_seconds=30,
            actions=[
                "He stares at a blank report, cursor blinking",
                "He types one rough sentence and hits enter",
                "A clean draft appears; he leans back, relieved",
            ],
        )
        self.assertIn("cursor blinking", board.shots[0].prompt)
        self.assertNotIn("cursor blinking", board.shots[1].prompt)
        self.assertEqual(board.shots[2].action,
                         "A clean draft appears; he leans back, relieved")

    def test_actions_must_match_shot_count(self):
        with self.assertRaises(ValueError):
            build_storyboard("Anything", total_seconds=30, actions=["only one"])
        with self.assertRaises(ValueError):
            build_storyboard("Anything", total_seconds=20, actions=["fine", "  "])

    def test_dialogue_and_subtitle_are_separate_fields(self):
        board = full_board(dialogues=["这表……在倒着走。"])
        self.assertEqual(board.shots[0].dialogue, "这表……在倒着走。")
        self.assertEqual(board.shots[0].subtitle, "这表……在倒着走。")
        self.assertIn("这表……在倒着走。", board.shots[0].prompt)
        self.assertIn("no subtitles burned", board.shots[0].prompt)
        self.assertEqual(board.shots[1].dialogue, "")

    def test_too_many_dialogues_rejected(self):
        with self.assertRaises(ValueError):
            build_storyboard("Anything", total_seconds=10, dialogues=["a", "b"])

    def test_reference_instruction_on_every_shot(self):
        board = full_board()
        for shot in board.shots:
            self.assertIn("reference/repairman.png", shot.generation_instruction)

    def test_reference_prompts_generated(self):
        board = full_board()
        self.assertIn("Character reference sheet", board.character_reference_prompt)
        self.assertIn("dark green work apron", board.character_reference_prompt)
        self.assertIn("Scene reference image", board.scene_reference_prompt)
        self.assertIn("no people", board.scene_reference_prompt)

    def test_workflow_requires_reference_and_frame_check(self):
        board = full_board()
        joined = " ".join(board.workflow)
        self.assertIn("reference", joined.lower())
        self.assertIn("frame-check", joined.lower())
        self.assertIn("re-roll", joined.lower())

    def test_first_and_last_frame_notes_present(self):
        board = full_board()
        for shot in board.shots:
            self.assertTrue(shot.first_frame)
            self.assertTrue(shot.last_frame)

    def test_negative_prompt_covers_known_failures(self):
        board = full_board()
        negative = board.shots[0].negative_prompt
        for phrase in ("no readable text", "no signage lettering",
                       "no extra fingers", "no face morphing",
                       "no wardrobe change", "no prop transformation"):
            self.assertIn(phrase, negative)


class WarningTests(unittest.TestCase):
    def test_missing_locks_warn(self):
        board = build_storyboard("Something happens", total_seconds=30)
        joined = " ".join(board.warnings)
        self.assertIn("character lock", joined.lower())
        self.assertIn("wardrobe lock", joined.lower())
        self.assertIn("scene lock", joined.lower())
        self.assertIn("prop lock", joined.lower())
        self.assertIn("reference image", joined.lower())

    def test_full_locks_no_lock_warnings(self):
        board = full_board()
        joined = " ".join(board.warnings).lower()
        self.assertNotIn("no character lock", joined)
        self.assertNotIn("no wardrobe lock", joined)
        self.assertNotIn("no prop lock", joined)

    def test_style_contradiction_warns(self):
        board = build_storyboard(
            "A stall at night", total_seconds=10,
            style="neon night market, natural light, daylight",
            actions=["He looks up"], **FULL_LOCKS)
        self.assertTrue(any("night" in w.lower() and "daylight" in w.lower()
                            for w in board.warnings))

    def test_short_last_shot_and_long_total_warn(self):
        board = build_storyboard("Long story", total_seconds=121,
                                 actions=["a"] * 13, **FULL_LOCKS)
        joined = " ".join(board.warnings)
        self.assertIn("120", joined)

    def test_bad_aspect_warns(self):
        board = build_storyboard("Anything", total_seconds=10, aspect_ratio="vertical",
                                 actions=["a"], **FULL_LOCKS)
        self.assertTrue(any("aspect" in w.lower() for w in board.warnings))

    def test_zh_warnings_and_labels(self):
        board = build_storyboard("一句话想法", total_seconds=10, language="zh")
        self.assertIn("分镜提示词包", board.to_markdown())
        self.assertTrue(any("缺人物锁定" in w for w in board.warnings))
        self.assertEqual(board.shots[0].beat, "钩子+落点")


class PresetTests(unittest.TestCase):
    def test_all_genres_have_skeletons_and_hooks(self):
        self.assertEqual(
            set(GENRES),
            {"comeback", "suspense", "healing", "workplace", "period", "scifi"})
        for preset in GENRES.values():
            self.assertEqual(len(preset["actions_en"]), 6)
            self.assertEqual(len(preset["actions_zh"]), 6)
            self.assertGreaterEqual(len(preset["hooks_en"]), 3)
            self.assertGreaterEqual(len(preset["hooks_zh"]), 3)

    def test_genre_skeleton_applies_at_six_shots(self):
        board = build_storyboard("a watch ticks backwards", total_seconds=60,
                                 genre="suspense", **FULL_LOCKS)
        self.assertIn("a watch ticks backwards", board.shots[0].action)
        self.assertTrue(any("skeleton" in w.lower() for w in board.warnings))

    def test_genre_skeleton_not_applied_at_other_counts(self):
        board = build_storyboard("a watch ticks backwards", total_seconds=30,
                                 genre="suspense", **FULL_LOCKS)
        self.assertTrue(any("6 shots" in w for w in board.warnings))

    def test_tool_presets_are_honest(self):
        self.assertEqual(set(TOOL_PRESETS), {"generic", "grok", "kling", "runway"})
        for preset in TOOL_PRESETS.values():
            self.assertFalse(preset["tested"])
            self.assertTrue(preset["guidance"])
        board = full_board(tool="grok")
        self.assertTrue(any("not individually tested" in g
                            for g in board.tool_guidance))

    def test_unknown_tool_and_genre_rejected(self):
        with self.assertRaises(ValueError):
            build_storyboard("Anything", tool="nope")
        with self.assertRaises(ValueError):
            build_storyboard("Anything", genre="nope")

    def test_recovery_playbook_bilingual(self):
        en = recovery_playbook("en")
        zh = recovery_playbook("zh")
        self.assertEqual(len(en), len(zh))
        self.assertGreaterEqual(len(en), 6)
        self.assertTrue(any("Face drift" in e["failure"] for e in en))
        self.assertTrue(any("换脸" in e["failure"] for e in zh))


class ExportAndCliTests(unittest.TestCase):
    def test_json_structure(self):
        board = full_board(dialogues=["line one"])
        data = json.loads(board.to_json())
        self.assertEqual(data["schema_version"], 2)
        self.assertEqual(data["shots"][0]["index"], 1)
        self.assertEqual(data["shots"][0]["beat_key"], "hook")
        self.assertEqual(data["shots"][4]["beat_key"], "climax")
        self.assertIn("character_reference_prompt", data)
        self.assertIn("workflow", data)
        self.assertIn("qa_checklist", data)
        self.assertIn("warnings", data)

    def test_markdown_contains_workflow_qa_and_honesty(self):
        md = full_board().to_markdown()
        self.assertIn("Required workflow", md)
        self.assertIn("QA checklist", md)
        self.assertIn("2026-12-14", md)
        self.assertIn("do not paste into the generator", md)

    def test_cli_list_and_recovery(self):
        self.assertEqual(cli_main(["--list-genres"]), 0)
        self.assertEqual(cli_main(["--list-tools"]), 0)
        self.assertEqual(cli_main(["--recovery", "--language", "zh"]), 0)

    def test_cli_strict_fails_on_warnings(self):
        self.assertEqual(cli_main(["An idea with no locks", "--strict"]), 2)

    def test_cli_full_run_json(self):
        import contextlib
        import io
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = cli_main([
                "A repairman fixes a backwards watch", "--seconds", "60",
                "--character", FULL_LOCKS["character_lock"],
                "--wardrobe", FULL_LOCKS["wardrobe_lock"],
                "--scene", FULL_LOCKS["scene_lock"],
                "--prop", FULL_LOCKS["prop_lock"],
                "--reference-image", "reference/repairman.png",
                "--genre", "suspense", "--format", "json",
            ])
        self.assertEqual(code, 0)
        data = json.loads(buf.getvalue())
        self.assertEqual(len(data["shots"]), 6)


if __name__ == "__main__":
    unittest.main()
