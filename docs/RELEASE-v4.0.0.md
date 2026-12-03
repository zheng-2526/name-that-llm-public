# Windows v4.0.0

首个面向公众的中英文 CPU 版，支持中文对话、英文对话和中文命题写作。支持范围、家族和各场景分母见首页。[使用说明与指标](../README.md)

公开应用逐条运行了冻结复测中的全部 2,919 条回答，与原复测决定一致。解压后的命令行对三个场景各验证了一个已知家族例子和一个拒判例子。另检查了空输入、短文本、超长文本、代码和其他语言。

发布页提供独立的 SHA256SUMS.txt。下载后，可在 PowerShell 中执行下列命令，将输出与校验文件中的值逐字比较。

```powershell
Get-FileHash -Algorithm SHA256 .\NameThatLLM-v4.0.0-Windows-x64.zip
```

若要重建该版本，将发布包中的两份模型参数解到同一目录，在本仓库 v4.0.0 标签运行以下命令。脚本只接收经过完整文件清单摘要核验的运行时，按已冻结的两份模型摘要核验参数，再组装 Windows 包。

```powershell
python tools/build_release.py --runtime-zip .\NameThatLLM-v4.0.0-Windows-x64.zip --weights .\unpacked\models --output .\dist
```
