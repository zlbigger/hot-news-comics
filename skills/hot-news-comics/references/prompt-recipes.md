# Prompt Recipes

## 默认中文直出

默认给用户中文结构化结果，图像提示词也默认用中文。成图里的标题、气泡、字幕、标牌和梗文案必须直接要求模型画成中文。只有用户明确要求英文时，才把解释、提示词和画面文字切换为英文；只有用户要求精确字体/发布级排版，或生成结果中文乱码时，才建议留白后期叠字。

## Prompt Anatomy

Use this order inside the Chinese image prompt:

1. Format and news/comic type.
2. Event facts and emotional angle.
3. Main characters or abstract roles.
4. Everyday metaphor and exact action.
5. Props that encode the facts.
6. Text placement with exact Chinese copy.
7. Art direction and exclusions.

Base style phrase:

> 精致竖版中文社媒热点漫画，粗黑描边，平涂高饱和色，柔和赛璐璐阴影，夸张但合适的漫画表情，简化背景，可读新闻道具，手机端热点梗图感

## Single Hot-Take Comic

Use for one clean trending-news joke.

```text
创作一张 4:5 竖版中文热点梗图漫画。事件：[新闻事实]。场景隐喻：[生活隐喻]。[角色/抽象对象 A] 正在 [动作]；[角色/公众/对手] 以 [情绪] 反应。用 [道具] 表现 [事实或数据]。画面顶部直接写中文标题「[标题]」，气泡/标牌直接写「[短句]」。风格：精致中文社媒漫画，粗黑描边，平涂高饱和色，柔和赛璐璐阴影，简单背景，不要英文主文案，不要官方徽标，不要照片写实。
```

## Public Reminder Poster

Use for weather, traffic, health, safety, scams, consumer alerts.

```text
创作一张 4:5 竖版公共提醒新闻漫画。主题：[提醒主题]。场景是 [城市/社区/车站/天气屏]，普通市民正在 [谨慎行动]，工作人员或提示牌正在 [提醒动作]。用 [预警牌/路牌/手机弹窗/账单] 表现关键信息。顶部标题直接写中文「[标题]」，提示牌直接写「[提醒短句]」。语气紧张但不恐慌，友好、清楚、可转发。不要灾难血腥，不要真实受害者，不要英文主文案。
```

## Three-Panel Reversal

Use for social reactions, entertainment gossip, tech launches, market swings.

```text
创作一张竖版三格中文新闻漫画，使用粗白分隔线。第一格：[角色/公众] 看到 [消息] 说「[短句]」。第二格：[事件升级/反转]，旁边用 [道具] 表现事实。第三格：[最终反应]，揭示笑点：[观点]。白色气泡里使用粗体中文漫画字，画面不要出现英文主文案。风格：干净数字社媒漫画，粗黑描边，平涂色，柔和赛璐璐阴影，简单背景。
```

## Sports Hot News

Use for football, basketball, tournaments, player performance, rivalries.

```text
创作一张 4:5 竖版体育热点漫画。比赛/事件：[事实]。[球员/球队/球迷] 穿 [颜色/号码]，正在 [动作]；对手或旁观者 [反应]。用 [比分牌/门票/奖杯/红牌/球] 表现结果。画面顶部直接写中文标题「[标题]」，比分牌或气泡写「[比分/短句]」。不要官方队徽堆叠，不要英文主文案。
```

## Final Negative Prompt

Use or adapt:

```text
photorealistic, 3D render, anime, watercolor, oil painting, generic clipart, messy sketch, tiny unreadable text, excessive logos, official seals, media logos, brand watermark, crowded background, long paragraphs, gore, panic bait, distorted hands, duplicated faces, uncanny realism
```
