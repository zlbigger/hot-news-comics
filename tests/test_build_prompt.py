from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path


SCRIPT_PATH = (
    Path(__file__).resolve().parents[1]
    / "skills"
    / "hot-news-comics"
    / "scripts"
    / "build_prompt.py"
)


spec = importlib.util.spec_from_file_location("build_prompt", SCRIPT_PATH)
build_prompt_module = importlib.util.module_from_spec(spec)
assert spec is not None
assert spec.loader is not None
spec.loader.exec_module(build_prompt_module)


class BuildPromptTest(unittest.TestCase):
    def test_build_prompt_keeps_chinese_text_visible(self) -> None:
        output = build_prompt_module.build_prompt(
            event="暴雨蓝色预警，南方多地强降雨",
            domain="social",
            metaphor="乌云水闸",
            mode="reminder",
            title="暴雨开闸",
            caption="出门看预警",
        )

        self.assertIn("画面顶部直接写中文标题「暴雨开闸」", output)
        self.assertIn("气泡/标牌/底部字幕直接写中文「出门看预警」", output)
        self.assertIn("公共提醒新闻漫画", output)
        self.assertIn("不要把标题、气泡和标牌改成英文", output)

    def test_build_prompt_uses_domain_hint_and_negative_prompt(self) -> None:
        output = build_prompt_module.build_prompt(
            event="科技新品发布后排队升级",
            domain="tech",
            metaphor="升级闸机",
            mode="single",
            title="升级排队",
            caption="先别急",
        )

        self.assertIn("发布会、手机、芯片、进度条、升级按钮、说明书", output)
        self.assertIn("tiny unreadable text", output)
        self.assertIn("official seals", output)


if __name__ == "__main__":
    unittest.main()
