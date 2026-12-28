# Reviplyx · 叠稿映读

## [⬇ Download Reviplyx.html · 直接下载 HTML 单文件](https://github.com/Swift-Cargo-Service-BV/Reviplyx/releases/latest/download/Reviplyx.html)

**You only need Reviplyx.html.** Double-click the downloaded file to open it in your desktop browser. No Python installation, environment setup, or ZIP download is required.

**只需下载 Reviplyx.html 一个文件。** 双击即可在桌面浏览器中使用，无需安装 Python、配置任何运行环境或下载 ZIP 压缩包。

---

**Compare two groups of tracked changes in one Word document, locally.**  
将 Word 文档中的修订者分为我方和对方，并排阅读双方修改后的段落。

[打开源码](Reviplyx.html) · [示例文档](Workshop-Plan.docx) · [中文说明](#中文说明) · [MIT](LICENSE)

## Try it in a minute

The interface is in Simplified Chinese. The sample opens automatically.

The built-in workshop plan has two editors. One changes the start time, the other changes the duration. Select **三方对比** to see how each edit reads in context.

| Our version (我方) | Original | Other side (对方) |
| --- | --- | --- |
| The session starts at **10:00** and lasts 45 minutes. | The session starts at 09:00 and lasts 45 minutes. | The session starts at 09:00 and lasts **60 minutes**. |

1. Select **打开 Word** or drop one unencrypted DOCX with tracked changes onto the page.
2. Assign authors to **我方** (our side), **对方** (the other side), or **共同基线** (changes shared by both groups). Unassigned edits are excluded from both sides. Our version stays on the left and the other side’s version stays on the right, regardless of author order.
3. Choose **独立还原** for parallel drafts. For sequential edits, select the group that edited first. The second group then includes the first group’s edits.
4. Search by text, author, or comment. Expand a paragraph to inspect individual edits. Export a Word comparison or Excel difference list.

The Word report covers all filtered pages. Excel includes differences and flagged paragraphs in the selection **and a separate sheet with every original comment**. Check names, file names, comments and notes before sharing. Downloading the original returns it unchanged.

## 中文说明

适合多人协作修改的方案、手册、论文或其他文稿。打开文件后即可体验内置示例。

- **看修改结果**　打开一份带修订的 Word 文件，按我方和对方分配作者。无论作者排列顺序如何，我方版本始终在左，对方版本始终在右。双方分别改稿时选“独立还原”，接续改稿时按实际先后选择顺序。
- **看修改过程**　选择“三方对比”在双方版本之间查看原文（窄屏时原文在上方）。展开段落可查作者、插入、删除和原文批注。“综合版本”接受全部修订，包括未分组作者的改动。
- **带走结果**　Word 导出筛选后的所有页。Excel 导出筛选中的差异和需复核项，并附全部原始批注。分享前请核对文件名、作者、备注和批注。下载原件会保留原文件的全部内容。
- **本地使用**　关闭页面或更换文件会清空分组、备注和译文。自动翻译取决于浏览器支持，首次使用可能下载语言包。也可手动录入译文，译文不随报表导出。

## Scope and privacy

The app processes documents in memory. It has no upload endpoint, telemetry, remote scripts or runtime dependencies. Optional translation uses the browser’s local Translator API and may require a language pack.

Use one DOCX up to 50 MB. This tool cannot compare two independent files or recover changes already accepted. Text reconstruction is approximate for nested edits, moves, paragraph marks and automatic numbering. Check the original for layout and complex changes.

仅支持一份不超过 50 MB 的 DOCX。已接受的修订无法逆推。编号、移动、交叉修订、嵌套修订及段落标记可能无法完整还原，请以原件为准。

## Contributing

Optional for development only · 仅供开发时选用

Run `python local.py` to serve the page on localhost. Press Ctrl+C to stop.

如需在本机启动开发服务器，可运行 `python local.py`，按 Ctrl+C 停止。

Edit the inline CSS and JavaScript in [Reviplyx.html](Reviplyx.html). Open the sample and check for two authors, twelve changes and four differing paragraphs. Test both export buttons. Please use synthetic examples in issue reports.

## License and attribution · 许可与署名

Copyright (c) 2026 Swift Cargo Service B.V.

Developed with assistance from ChatGPT and Codex. The [MIT License](LICENSE) permits use, modification and commercial redistribution without a license fee. Include the copyright and permission notices in all copies or substantial portions of the software. The standalone HTML file includes the full license.

本项目由 Swift Cargo Service B.V. 发布，开发过程中使用了 ChatGPT 和 Codex 辅助编程。采用 MIT 许可证，可免费使用、修改及商用。复制软件或其实质部分时，请保留公司版权声明和许可声明。
