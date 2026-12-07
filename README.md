# Name That LLM · 多语言模型来源识别

给它一条中文或英文的模型回答，选择写作或对话场景，查看本地模型能否给出作者家族候选。证据不足时，软件会直接显示“证据不足”。适合研究不同模型的写作习惯，也欢迎反馈难以判断的例子。

**[下载最新版 Windows x64 软件](https://github.com/zheng-2526/name-that-llm-public/releases/latest)** · [识别方法与评测](docs/METHOD.md) · [支持项目](SUPPORT.md)

## 内部数据征集

参与者可以把自己选定的真实 AI 回答整理成 ZIP，以邮件附件发至 [08250735@cumt.edu.cn](mailto:08250735@cumt.edu.cn)。请先核对回答来源、脱敏内容和使用意愿。GitHub 仓库只提供工具与说明。

[提交步骤与收集范围](https://github.com/zheng-2526/name-that-llm-public/blob/main/CONTRIBUTING.md) · [下载离线勾选与打包页](https://github.com/zheng-2526/name-that-llm-public/raw/refs/heads/main/docs/data-collection/select-and-pack.html?download=1) · [复制给 AI 的整理指令](https://raw.githubusercontent.com/zheng-2526/name-that-llm-public/main/docs/data-collection/AI-INSTRUCTIONS.txt)

## 运行软件

1. 从发布页的 Assets 下载 `NameThatLLM-v4.0.0-Windows-x64.zip` 并完整解压。GitHub 自动生成的 Source code 压缩包只包含源码。
2. 双击 `Start.cmd`，粘贴一条回答，尽量保留原始段落、加粗和列表。
3. 选择与文本相符的场景，再点“识别回答”。来源未确定时，界面会分别给出各场景的结果。软件使用 CPU，可离线运行。

也可以从 Windows 命令行读取 UTF-8 文本并输出 JSON。

```bat
Start.cmd --input "answer.txt" --scope chat --output "result.json"
```

`--scope` 支持 `chat`、`writing` 和 `auto`。从源码运行需要 Python 3.11 或以上、Tk 和 NumPy，并将同一版本发布包内的两份 `.npz` 放入 `models/`。运行 `python app.py` 即可。

## v4.0.0 经独立复测的范围

| 场景 | 可给出的家族候选 | 已知回答中给出候选 | 已给候选中正确 | 候选外回答被误认 |
| --- | --- | ---: | ---: | ---: |
| 中文对话 | Claude、GPT、Gemini | 158/335 | 147/166（88.6%） | 8/143 |
| 中文命题写作 | Claude、GLM、GPT、Gemini、豆包 | 466/613 | 400/469（85.3%） | 3/92 |
| 英文对话 | Claude、GPT、Gemini | 353/741 | 300/402（74.6%） | 49/995 |

三个场景共覆盖五个家族。“已给候选中正确”的分母包含候选外误认。英文对话中，741 条目标家族回答只有 353 条得到候选。中文命题写作的候选外对照只有 Llama，换成其他作者时误认率可能不同。

单条输入为 40 至 20,000 个规范化字符。结果只精确到家族；识别人类写作、判断某人是否使用 AI、识别具体模型版本都超出本次验证范围。
