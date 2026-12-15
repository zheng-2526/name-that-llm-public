# 只看一条 AI 回答，怎样推测它来自哪个模型？

Name That LLM 分析一条回答的文字和排版，找出写作习惯与它最接近的模型家族。你只需粘贴回答正文，选择对话或写作场景。软件在本机完成识别，可以离线使用。

## 软件会给出哪些结果？

| 场景 | 可能显示的模型家族 |
| --- | --- |
| 中文对话、英文对话 | Claude、GPT、Gemini |
| 中文命题写作 | Claude、GPT、Gemini、GLM、豆包 |

比如，给模型一道中文作文题，把它写的文章粘贴到软件里，选择“中文命题写作”。如果结果是“豆包”，说明这篇文章的写作特征更接近豆包系列。具体使用了哪个版本，仅凭文字很难确认。

## 软件看哪些线索？

- **用词和句式**　不同模型常用的词组、开头和收尾方式可能不同。软件会综合整段回答里的这些线索。
- **文章结构**　对于中文命题写作，软件还会参考句子长短、标点、分段与列表等特征。

如果多个家族的写法过于相似，或文字提供的线索太少，软件会显示“证据不足”。选择“来源未确定”时，可以分别查看各个适用场景的判断。

## 哪些情况容易误判？

模型可能模仿同一种写作风格，支持范围以外的模型也可能被认成表中的家族。翻译、人工改写和重新排版都会影响判断。使用时，尽量保留一条回答的完整原文。

这个工具适合研究模型的写作习惯。仅凭识别结果，无法判断作者是否使用了 AI。

## 数据来源

中英文对话评测使用 Arena，中文命题写作评测使用 HoWToBench。研究还使用了 Name That LLM 扩展语料。各数据源的使用条件见原发布页。[Arena](https://huggingface.co/datasets/lmarena-ai/arena-human-preference-140k) · [HoWToBench](https://huggingface.co/datasets/andrewzhuoerfeng/HowToBench) · [Name That LLM 扩展语料](https://www.kaggle.com/datasets/prvsiyan/prvsiyans-extended-name-that-llm-dataset)

[返回项目首页](../README.md) · [下载 Windows 版](https://github.com/zheng-2526/name-that-llm-public/releases/latest)
