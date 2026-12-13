import json
import unittest

from storyboard_prompt_kit import build_storyboard


class BuildStoryboardTests(unittest.TestCase):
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

    def test_locks_are_repeated_in_every_prompt(self):
        board = build_storyboard(
            "A miner walks home at dawn",
            total_seconds=20,
            character_lock="man in his 30s, short black hair, gray work jacket",
            scene_lock="narrow lane, cold green morning light",
        )
        for shot in board.shots:
            self.assertIn("gray work jacket", shot.prompt)
            self.assertIn("cold green morning light", shot.prompt)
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
        self.assertIn("hits enter", board.shots[1].prompt)
        self.assertNotIn("cursor blinking", board.shots[1].prompt)
        self.assertEqual(board.shots[2].action, "A clean draft appears; he leans back, relieved")

    def test_actions_must_match_shot_count(self):
        with self.assertRaises(ValueError):
            build_storyboard("Anything", total_seconds=30, actions=["only one"])
        with self.assertRaises(ValueError):
            build_storyboard("Anything", total_seconds=20, actions=["fine", "  "])

    def test_json_and_markdown_exports(self):
        board = build_storyboard("一句话想法", total_seconds=10, language="zh")
        data = json.loads(board.to_json())
        self.assertEqual(data["shots"][0]["index"], 1)
        self.assertIn("分镜提示词", board.to_markdown())


if __name__ == "__main__":
    unittest.main()
