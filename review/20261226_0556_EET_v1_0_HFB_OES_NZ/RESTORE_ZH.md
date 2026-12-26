# 恢复外部参考质量表

公开归档不包含十份第三方原始文件。[原始清单](source/table_sources.json) 记录了文件名、公开网址、字节数和 SHA-256 校验值。脚本可恢复三份 O2scl HFB 表、两份 LISE++ 表、三份 HFB-24 文本表以及 AME2003 和 AME2012。请在归档根目录使用 Python 3.10 或更高版本。

离线恢复时，请指定直接存放原始文件的目录，例如本地完整版的 source 文件夹。

```bash
python restore_inputs.py --from-dir /path/to/complete/source
```

也可以通过 HTTPS 从 raw.githubusercontent.com 和 amdc.impcas.ac.cn 下载缺失的文件。

```bash
python restore_inputs.py
```

脚本先核实现有文件，再暂存并校验缺失的输入，仅新建不存在的文件，随后回读复核。若发现不一致，程序会停止。请另行保留不同版本，核实其来源后再重试。不要为接受其他版本而更改原始清单。十份文件均核验通过后，可按主说明文档复现数值审查。[测试记录](restore_test.log) 覆盖离线恢复。在线下载取决于外部网站的可用性。
