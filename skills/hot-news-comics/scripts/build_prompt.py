#!/usr/bin/env python3
"""Build a Chinese hot-news comic prompt draft."""

from __future__ import annotations

import argparse
import textwrap


STYLE = (
    "精致竖版中文社媒热点漫画，粗黑描边，平涂高饱和色，柔和赛璐璐阴影，"
    "夸张但合适的漫画表情，简化背景，可读新闻道具，手机端热点梗图感"
)

DOMAIN_HINTS = {
    "social": "普通市民、工作人员、公共提示牌、城市街口或社区场景",
    "sports": "球员、球迷、比分牌、门票、奖杯或球场场景",
    "entertainment": "热搜榜、直播间、片场、麦克风、手机弹窗",
    "tech": "发布会、手机、芯片、进度条、升级按钮、说明书",
    "finance": "收银台、账单、价格牌、钱包、曲线图、购物车",
    "work": "办公室、工牌、日历、打卡机、咖啡和会议桌",
}


def build_prompt(event: str, domain: str, metaphor: str, mode: str, title: str, caption: str) -> str:
    domain_hint = DOMAIN_HINTS.get(domain, DOMAIN_HINTS["social"])
    if mode == "reminder":
        comic_type = "公共提醒新闻漫画"
        tone = "语气紧张但不恐慌，友好、清楚、可转发"
    elif mode == "strip":
        comic_type = "竖版三格反转新闻漫画"
        tone = "用三格表现铺垫、升级和反转"
    else:
        comic_type = "单格热点梗图漫画"
        tone = "一个清楚视觉笑点，两秒内能看懂"

    image_prompt = (
        f"创作一张 4:5 竖版中文{comic_type}。事件：{event}。"
        f"领域线索：{domain_hint}。场景隐喻：{metaphor}。"
        "用具体道具表现新闻事实，例如天气屏、热搜榜、比分牌、账单、闸机、手机弹窗、路牌或提示牌。"
        f"画面顶部直接写中文标题「{title}」，气泡/标牌/底部字幕直接写中文「{caption}」。"
        "画面文字必须直接出现在图中，不要留白等待后期叠字，不要把标题、气泡和标牌改成英文。"
        f"美术方向：{STYLE}。{tone}。避免官方徽标、媒体 logo、真实商标和过多小字。"
    )

    negative = (
        "photorealistic, 3D render, anime, watercolor, oil painting, generic clipart, messy sketch, "
        "tiny unreadable text, excessive logos, official seals, media logos, brand watermark, crowded background, "
        "long paragraphs, gore, panic bait, distorted hands, duplicated faces, uncanny realism"
    )

    return textwrap.dedent(
        f"""\
        创意梗概:
        把「{event}」翻译成「{metaphor}」这个生活场景，用清楚道具和短中文文案做成热点新闻漫画。

        图像提示词:
        {image_prompt}

        画面文字:
        标题：{title}
        气泡/字幕：{caption}

        负面提示词:
        {negative}

        制作备注:
        默认直接生成中文画面文字，不先出留白底图；标题和气泡越短越稳。默认比例 4:5，短视频封面可改 9:16。涉及灾难、案件、未成年人或未核实指控时，改用公共提醒或中性表达。
        """
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Build a Chinese hot-news comic prompt draft.")
    parser.add_argument("event", help="Hot news event or topic")
    parser.add_argument("--domain", default="social", choices=sorted(DOMAIN_HINTS), help="News domain")
    parser.add_argument("--metaphor", default="热搜闸机", help="Everyday visual metaphor")
    parser.add_argument("--mode", default="single", choices=["single", "reminder", "strip"], help="Comic structure")
    parser.add_argument("--title", default="今日热点", help="Short Chinese title")
    parser.add_argument("--caption", default="先看重点", help="Short Chinese bubble/sign text")
    args = parser.parse_args()

    print(build_prompt(args.event, args.domain, args.metaphor, args.mode, args.title, args.caption))


if __name__ == "__main__":
    main()
