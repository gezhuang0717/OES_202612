# macOS · 中文稿编译

完整解压 ZIP 并保留 ZH 下的 figures 和 fonts 目录。建议使用完整 MacTeX。打开终端，输入 cd 和一个空格，将 ZH 文件夹拖到终端窗口，按回车。再运行

```bash
bash build_mac.command
```

生成 build/OES_ZH.pdf，保留原始 PDF。也可以在 TeXShop 中打开 OES_ZH.tex，选择 XeLaTeX，连续编译三次。不要使用 pdfLaTeX。参考文献已写入正文，无需运行 BibTeX。若安装的是精简版 TeX，缺少 REVTeX 或 xeCJK 时请改用完整 MacTeX。也可在未安装 XeLaTeX 的系统上用 Tectonic，首次运行可能需要联网获取宏包。

随附字体为按原稿字符提取的简体中文常规和粗体子集，按 OFL 授权。无需安装系统字体。新增汉字时，请检查日志中的 Missing character，必要时采用完整的 Noto Serif CJK SC 字体并更新字体声明，或用原字体集合及仓库中的 subset_fonts.py 重新生成子集。图中易出现字体兼容问题的文字已转为矢量轮廓。

# English

Extract the complete ZIP. From the ZH directory run the command above with full MacTeX. The script runs XeLaTeX three times or uses Tectonic when XeLaTeX is absent. It keeps the reference PDF intact and writes build/OES_ZH.pdf. In TeXShop use XeLaTeX. No external bibliography is required. The supplied SC fonts cover the manuscript only. After adding new characters, check the log or rebuild the subsets from the original Noto CJK collections. The build was tested on Linux with XeLaTeX and Tectonic. Native macOS Preview and TeXShop still require a Mac for verification.
