# Windows v4.0.0

粘贴一条 AI 回答，Name That LLM 会在本机推测它来自哪个模型家族。中文和英文对话可显示 Claude、GPT 或 Gemini，中文命题写作还可显示 GLM 或豆包。把握不够时，软件显示“证据不足”。[下载 Windows x64 软件](https://github.com/zheng-2526/name-that-llm-public/releases/tag/v4.0.0) · [使用说明](../README.md) · [各家族的样本数和实测表现](METHOD.md)

我们用 2,919 条复测回答检查了桌面版，软件对每一条的判断都与研究程序一致。这项检查验证了打包前后的行为。以中文对话为例，软件给出家族名称的 166 次判断中，有 147 次与真实来源相符。

解压后，我们逐个测试了三个场景的图形界面按钮，并在命令行中分别验证了给出名称和显示“证据不足”的情况。另检查了空输入、短文本、超长文本、代码和其他语言。

发布页提供独立的 SHA256SUMS.txt。下载后，可在 PowerShell 中执行下列命令，将输出与校验文件中的值逐字比较。

```powershell
Get-FileHash -Algorithm SHA256 .\NameThatLLM-v4.0.0-Windows-x64.zip
```

若要重建该版本，将发布包解压到 `unpacked` 目录，切换到本仓库的 `v4.0.0` 标签后运行以下命令。脚本核对 Python 运行环境和两份模型参数的校验值后，再组装 Windows 包。

```powershell
python tools/build_release.py --runtime-zip .\NameThatLLM-v4.0.0-Windows-x64.zip --weights .\unpacked\models --output .\dist
```
