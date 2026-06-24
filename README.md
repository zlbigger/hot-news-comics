# Hot News Comics

默认中文直出的热点新闻漫画 Codex 插件。它把社会新闻、体育赛事、娱乐热搜、科技产品、财经消费和城市生活话题，改写成适合社媒发布的竖版漫画创意、画面文案和图像生成提示词。

## 能做什么

- 把热点事件转成一个清楚的视觉隐喻和中文 punchline。
- 输出中文结构：创意梗概、图像提示词、画面文字、负面提示词、制作备注。
- 默认要求标题、气泡、字幕、标牌等中文文字直接出现在成图里。
- 对灾难、案件、未成年人、未核实传闻等内容使用公共提醒或中性表达。
- 附带一个 Python helper，可快速生成中文 prompt 草稿。

## 仓库结构

```text
.codex-plugin/plugin.json
skills/hot-news-comics/SKILL.md
skills/hot-news-comics/agents/openai.yaml
skills/hot-news-comics/references/prompt-recipes.md
skills/hot-news-comics/references/style-guide.md
skills/hot-news-comics/scripts/build_prompt.py
tests/test_build_prompt.py
```

## 快速使用

直接运行 helper：

```bash
python3 skills/hot-news-comics/scripts/build_prompt.py \
  "暴雨蓝色预警，南方多地强降雨" \
  --domain social \
  --metaphor "乌云水闸" \
  --mode reminder \
  --title "暴雨开闸" \
  --caption "出门看预警"
```

输出会包含可直接交给图像模型的中文漫画提示词。

## 在 Codex 中安装

把仓库 clone 到你的个人插件目录或个人技能目录中，并确保 `.codex-plugin/plugin.json` 与 `skills/` 保持在同一目录下。

```bash
git clone https://github.com/zlbigger/hot-news-comics.git
```

然后在 Codex 中调用：

```text
使用 $hot-news-comics 把今天这个热点做成中文社媒漫画。
```

## 开发与测试

```bash
python3 -m unittest discover -s tests
```

测试覆盖 helper 的中文标题、字幕、领域参数和安全负面提示词输出。

## 事实与安全边界

- “今天、最新、刚刚”等时效内容应先核对可靠来源。
- 不把未证实指控画成既定事实。
- 不消费具体受害者、伤亡细节、未成年人或私人身份信息。
- 公共提醒类内容强调共情、提醒和解决问题，不制造恐慌。

## License

MIT
