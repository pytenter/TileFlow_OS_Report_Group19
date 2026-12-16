# TileFlow OS · 第 19 组操作系统课程设计报告

[查看第四版 PDF](preview/TileFlow_OS_Report_Group19.pdf) · [下载 LaTeX 工程](https://github.com/pytenter/TileFlow_OS_Report_Group19/archive/refs/heads/main.zip) · [打开主文件](main.tex)

本仓库收录 TileFlow OS 的英文课程设计报告。报告以图像分块处理为例，介绍 Linux 多进程协作、六种调度策略、自建文件系统和故障恢复，并给出运行步骤与实验结果。[系统实现和运行说明](https://github.com/genius-horse/tileflow-os)在项目仓库中。

## 第四版看点

第四版在前 3 章加入 **5 组实机画面**，共用到 12 帧视频截图。报告仍为 33 页，包含封面、教师评语页和 31 页正文。下表的 PDF 页码从封面算起，视频时间从本次演示录像开头算起。

| 章节 | PDF 页码 | 视频时间 | 观察重点 |
| --- | --- | --- | --- |
| [第 1 章 · 引言](chapters/01-introduction.tex) | 3 | 00:35.5–00:42.0 | 预览从普通任务 81 切到高优任务 83，随后回到任务 81 |
| [2.4 · 工作进程](chapters/02-implementation.tex) | 7 | 00:14.0–00:18.9 | 管理员终止一个工作进程后，只有第一个槽位的 PID 发生变化 |
| [2.9 · 故障恢复](chapters/02-implementation.tex) | 12 | 01:06.6–01:31.5 | 主服务重启后恢复四个工作进程，任务 85 保留 10 个图块并补算其余 20 个 |
| [2.12 · 运行监控](chapters/02-implementation.tex) | 15 | 01:07.2 | 同一帧中的四条进程时间线和两条就绪队列，可对照查看派发情况 |
| [3.2 · 启动服务](chapters/03-execution.tex) | 16 | 00:00.0–00:03.3 | 从三个账户中选择 Alice，进入调度台并找到运行样例的入口 |

这些截图来自一段约 3 分 7 秒的演示录像。[第 4 章](chapters/04-results.tex)还引用了其他答辩录像和独立验收测试。核对任务号、进程号和耗时时，请使用同一次运行的记录。

## 编译报告

**Overleaf**　下载上方的 ZIP，在 Overleaf 中选择“新建项目 → 上传项目”。确认主文件为 `main.tex`，编译器为 **XeLaTeX**。工程已包含所需截图和矢量图，编译时无需原视频或 Python。

**本地编译**　安装 TeX Live 或 MacTeX，进入 `main.tex` 所在目录，运行两次 XeLaTeX 以更新书签和正文总页数。

```sh
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

本地输出为 `main.pdf`。检查排版后，如需同步仓库预览，请用它更新 [preview/TileFlow_OS_Report_Group19.pdf](preview/TileFlow_OS_Report_Group19.pdf)。

预览版使用 Times New Roman 和宋体（Songti SC）。完整 TeX Live 环境会优先使用 TeX Gyre Termes 和 Fandol 宋体。字体不同可能使分页略有变化。

## 编辑指南

| 修改内容 | 文件与方法 |
| --- | --- |
| 封面信息 | [metadata.tex](metadata.tex) 管理组号、姓名、课程和日期。课程编号沿用原稿的空白栏，可在 `\newcommand{\courseID}{}` 的最后一对花括号中填写。 |
| 封面和评语页 | [frontmatter.tex](frontmatter.tex) 控制前两页。正文从第 1 页开始编号。 |
| 正文与表格 | [chapters/](chapters/) 按章节组织。`ReportTable` 的第一个参数是表题，正文表格自动编号。 |
| 视频关键帧 | [frames/README.md](frames/README.md) 记录时间点和裁切坐标。`\filmshot` 控制宽度、图片、裁切、英文标题和时间。 |
| 8 张矢量流程图 | [diagrams/](diagrams/) 保存成图。修改 [绘图源码](figure-source/render.py) 后按[绘制说明](figure-source/README.md)重新生成。图注由 `\processdiagram` 控制。 |
| 16 张原图和校标 | [figures/](figures/) 保存原始素材。使用 `\reportfigure` 修改正文图注。 |
| 版式和页脚 | [layout.tex](layout.tex) 设置字体、页边距、图注与表格样式。更新内容后检查 `\clearpage` 前后的分页。 |

图表按 Diagram 1–8、Figure 1–16 和 Table 1–17 分别编号。视频画面用时间戳标识，保留原有图表引用。

[对照第三版](https://github.com/pytenter/TileFlow_OS_Report_Group19/tree/ef28cc1d0b48adad3e7c3821b922c2e3d1ba0375)
