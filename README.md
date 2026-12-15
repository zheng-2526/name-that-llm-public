# Name That LLM · 多语言模型来源识别

只看一条 AI 回答，能看出它更像哪个模型写的吗？Name That LLM 会分析回答里的用词、句式和排版，在本机给出一个可能的模型家族，例如 GPT 或 Claude。把握不够时，软件会显示“证据不足”。

“家族”指同一系列的模型。比如，看到 **GPT** 表示这段文字的特征更接近 GPT 系列，具体版本仍然未知。这个工具适合比较模型的写作习惯，无法据此认定一段文字由人还是 AI 撰写。

**[下载最新版 Windows x64 软件](https://github.com/zheng-2526/name-that-llm-public/releases/latest)** · [识别方法与评测](docs/METHOD.md) · [支持项目](SUPPORT.md)

## v4.0.0 能识别哪些模型

| 你提供的回答 | 软件可能显示的家族 |
| --- | --- |
| 中文对话或英文对话 | Claude、GPT、Gemini |
| 中文命题写作 | Claude、GPT、Gemini、GLM、豆包 |

例如，向模型提问“为什么会有潮汐？”后得到的解释适合选“对话回答”。请模型以“海边的一天”为题写一篇中文短文，得到的文章适合选“中文命题写作”。英文故事超出当前验证范围。

## 运行软件

1. 从发布页的 Assets 下载 `NameThatLLM-v4.0.0-Windows-x64.zip` 并完整解压。GitHub 自动生成的 Source code 压缩包只包含源码。
2. 双击 `Start.cmd`，只粘贴一条回答的正文，保留原始段落、加粗和列表。软件支持 40 至 20,000 个字符，连续空白按一个空格计算。
3. 选择场景，点“识别回答”。如果拿不准场景，选择“来源未确定”查看各场景的判断。软件使用 CPU，可离线运行。

也可以从 Windows 命令行读取 UTF-8 文本并输出 JSON。

```bat
Start.cmd --input "answer.txt" --scope chat --output "result.json"
```

`--scope` 支持 `chat`、`writing` 和 `auto`。从源码运行需要 Python 3.11 或以上、Tk 和 NumPy，并将同一版本发布包内的两份 `.npz` 放入 `models/`。运行 `python app.py` 即可。

## 有多少回答能得到判断，判断有多准

评测关注八个家族，分别是 **Claude、GPT、Gemini、GLM、豆包、DeepSeek、Kimi 和 Qwen（通义千问）**。各场景实际收集到的家族不同。DeepSeek、Kimi 和 Qwen 的回答也参与了测试，但 v4.0.0 还不能给出这三个名称。

| 场景 | 八个家族的回答中，有多少得到判断 | 所有判断中，有多少正确 | 其他家族的回答中，有多少被误认 |
| --- | ---: | ---: | ---: |
| 中文对话 | 158/335（47.2%） | 147/166（88.6%） | 8/143（5.6%） |
| 中文命题写作 | 466/613（76.0%） | 400/469（85.3%） | 3/92（3.3%） |
| 英文对话 | 353/741（47.6%） | 300/402（74.6%） | 49/995（4.9%） |

以中文对话为例，软件对 335 条来自 Claude、GPT、Gemini、DeepSeek 和 Qwen 的回答给出了 158 次判断。另外 143 条来自其他家族，其中 8 条也被误认成了表中支持的家族。所以软件一共报出了 166 次家族名称，猜对 147 次。**88.6% 是软件给出家族名称时的正确率。** [查看各家族的实测条数和计算方法](docs/METHOD.md)

## 参与内部数据征集

参与者可以把自己选定的真实 AI 回答整理成 ZIP，以邮件附件发至 [08250735@cumt.edu.cn](mailto:08250735@cumt.edu.cn)。请先核对回答来源、脱敏内容和使用意愿。GitHub 仓库只提供工具与说明。

[提交步骤与收集范围](https://github.com/zheng-2526/name-that-llm-public/blob/main/CONTRIBUTING.md) · [下载离线勾选与打包页](https://github.com/zheng-2526/name-that-llm-public/raw/refs/heads/main/docs/data-collection/select-and-pack.html?download=1) · [复制给 AI 的整理指令](https://raw.githubusercontent.com/zheng-2526/name-that-llm-public/main/docs/data-collection/AI-INSTRUCTIONS.txt)
