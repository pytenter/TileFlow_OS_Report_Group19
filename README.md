# TileFlow OS · 第 19 组操作系统课程设计报告

**[第七版完整报告 · 40 页](preview/TileFlow_OS_Report_Group19.pdf)** · [七项改进速览 · 7 页](preview/TileFlow_OS_Highlights_v7.pdf) · [下载 LaTeX 工程 ZIP](https://github.com/pytenter/TileFlow_OS_Report_Group19/archive/refs/heads/main.zip)

[打开 LaTeX 主文件](main.tex) · [第三章源码](chapters/03-execution.tex) · [第四章源码](chapters/04-results.tex) · [帧时间与裁切坐标](frames/README.md)

本仓库收录 TileFlow OS 的英文课程设计报告。报告以图像分块处理为例，介绍 Linux 多进程协作、六种调度策略、自建文件系统和故障恢复，并给出运行步骤与实验结果。[系统实现和运行说明](https://github.com/genius-horse/tileflow-os)在项目仓库中。

## 第七版 · 验收与实验分析

报告沿用英文四章结构，含封面、评语页和 38 页正文。全篇收录 22 张矢量图、16 幅编号插图、21 张表格和 25 帧演示画面。

下表的页码从完整 PDF 的封面算起。七页速览按同一顺序摘录，保留原页脚。下载完整 PDF 后，可从第 4 页的验收表点击章节号跳转，正文中的方括号编号指向第 4.15 节。

| PDF 页码 | 章节 | 新增或改进内容 |
| --- | --- | --- |
| 4 | 1.2 | 课程基本要求和四项选做的验收结果与章节链接 |
| 12 | 2.7 | [从文件偏移量追踪 inode 指针、物理块和位图](diagrams/05-addresses.pdf) |
| 18 | 2.13 | 七种并发与一致性风险、保护机制和可观察结果 |
| 27 | 4.4 | [作业 1 图块 6 的重试时间轴](diagrams/17-timing.pdf)与两次尝试的起止时间 |
| 30 | 4.6 | [删除文件后归还的 158 个块](diagrams/18-reuse.pdf)，以及重新分配和重开镜像后的计数 |
| 34 | 4.9 | [六种调度策略的等待与周转时间](diagrams/20-policies.pdf)，基于 [18 轮实验数据](evidence/trials.csv) |
| 40 | 4.15 | 10 条编号参考资料与复现实验说明 |

### 如何核对实验结果

- **故障重试**　[事件和尝试记录](evidence/observations.json)列出首次派发、退出、重新入队、再派发和提交。图块 6 等待了 6,209 ms 才获得第二次派发。
- **磁盘回收**　[实测计数](evidence/recycle.csv)来自 macOS 上的独立磁盘模块补测。删除文件后，空闲块从 3,806 恢复到 3,964。按[复现说明](evidence/README.md)在提交包的 `01_Source_and_Run` 目录运行测试。
- **调度对比**　Linux 上每种策略各测三轮，图中展示中位数。完整 Linux 验收记录和离线校验脚本位于课程提交包的 `02_Test_and_Acceptance` 目录。

## 第四章视频截图

第四章保留原有 Figure 编号、表格数据和第五版新增的 13 帧视频截图。全篇使用 25 帧原始 PNG，不需要视频文件。下列页码从封面算起。

| 章节 | PDF 页码 | 视频时间 | 内容 |
| --- | --- | --- | --- |
| 4.8 | 32 | 02:57.5、03:01.0 | 整盘恢复的进行中与完成状态，左侧预览取自答辩材料 |
| 4.9 | 33 | 02:02.1、02:05.3、02:08.8 | Priority、SJF、MLFQ 三轮回放。各回放时间轴独立，表 20 数据来自另一组测试 |
| 4.10 | 35 | 01:40.81、01:40.84 | 第 29 次读取淘汰块 0，第 30 次读取出现首次命中差异 |
| 4.12 | 37 | 02:17.4、02:19.5、02:24.5、02:25.7 | 三线程死锁的回滚和结束，银行家算法下的分配与安全完成 |
| 4.13 | 38 | 02:37.6、02:37.7 | 空队列上的消费者等待和产品入队后的唤醒 |

[第四章](chapters/04-results.tex) 使用 `\sourceview` 显示原图的一部分。裁切参数按左、下、右、上顺序指定裁掉的边距，单位为 bp。`\viewlabel` 定义画面标题和来源，`\runrow` 并列显示行名、时刻与截图。所有裁切只影响排版。恢复和调度实验中的视频时间是录像内的位置，不是操作耗时。

## 前三章实机画面

前 3 章包含 **5 组实机画面**，共用到 12 帧视频截图。下表的 PDF 页码从封面算起，视频时间从本次演示录像开头算起。

| 章节 | PDF 页码 | 视频时间 | 观察重点 |
| --- | --- | --- | --- |
| [第 1 章 · 引言](chapters/01-introduction.tex) | 3 | 00:35.5–00:42.0 | 预览从普通任务 81 切到高优任务 83，随后回到任务 81 |
| [2.4 · 工作进程](chapters/02-implementation.tex) | 8 | 00:14.0–00:18.9 | 管理员终止一个工作进程后，只有第一个槽位的 PID 发生变化 |
| [2.9 · 故障恢复](chapters/02-implementation.tex) | 14 | 01:06.6–01:31.5 | 主服务重启后恢复四个工作进程，任务 85 保留 10 个图块并补算其余 20 个 |
| [2.12 · 运行监控](chapters/02-implementation.tex) | 17 | 01:07.2 | 同一帧中的四条进程时间线和两条就绪队列，可对照查看派发情况 |
| [3.2 · 启动服务](chapters/03-execution.tex) | 20 | 00:00.0–00:03.3 | 从三个账户中选择 Alice，进入调度台并找到运行样例的入口 |

这些截图来自一段约 3 分 7 秒的演示录像。[第 4 章](chapters/04-results.tex)还引用了其他答辩录像和独立验收测试。核对任务号、进程号和耗时时，请使用同一次运行的记录。

## 编译报告

**Overleaf**　使用顶部下载的工程 ZIP，在 Overleaf 中选择“新建项目 → 上传项目”。确认主文件为 `main.tex`，编译器为 **XeLaTeX**。工程已包含所需截图和矢量图，编译时无需原视频或 Python。

**本地编译**　安装 TeX Live 或 MacTeX，进入 `main.tex` 所在目录，运行两次 XeLaTeX 以更新书签和正文总页数。

```sh
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

本地输出为 `main.pdf`。发布新版时同步更新[完整报告预览](preview/TileFlow_OS_Report_Group19.pdf)。编译不依赖 `preview/` 目录。

预览版使用 Times New Roman 和宋体（Songti SC）。完整 TeX Live 环境会优先使用 TeX Gyre Termes 和 Fandol 宋体。字体不同可能使分页略有变化。

## 编辑指南

| 修改内容 | 文件与方法 |
| --- | --- |
| 封面信息 | [metadata.tex](metadata.tex) 管理组号、姓名、课程和日期。课程编号沿用原稿的空白栏，可在 `\newcommand{\courseID}{}` 的最后一对花括号中填写。 |
| 封面和评语页 | [frontmatter.tex](frontmatter.tex) 控制前两页。正文从第 1 页开始编号。 |
| 正文与表格 | [chapters/](chapters/) 按章节组织。`ReportTable` 的第一个参数是表题，正文表格自动编号。 |
| 视频关键帧 | [frames/README.md](frames/README.md) 记录时间点和裁切坐标。`\filmshot` 控制宽度、图片、裁切、英文标题和时间。 |
| 22 张矢量图 | [diagrams/](diagrams/) 保存成图。修改 [绘图源码](figure-source/render.py) 后按[绘制说明](figure-source/README.md)重新生成。图注由 `\processdiagram` 控制。 |
| 16 张原图和校标 | [figures/](figures/) 保存原始素材。第四章使用 `\captionof{figure}` 设置图注。 |
| 版式和页脚 | [layout.tex](layout.tex) 设置字体、页边距、图注与表格样式。更新内容后检查 `\clearpage` 前后的分页。 |

图表按 Diagram 1–22、Figure 1–16 和 Table 1–21 分别编号。视频画面用时间戳标识，保留原有图表引用。

## 历史版本

[第六版源码](https://github.com/pytenter/TileFlow_OS_Report_Group19/tree/ab0e16bd1324247722d01426b9b8a19bbb47a360) · [第六版完整报告](https://github.com/pytenter/TileFlow_OS_Report_Group19/blob/ab0e16bd1324247722d01426b9b8a19bbb47a360/preview/TileFlow_OS_Report_Group19.pdf) · [第六版第三、四章](preview/TileFlow_OS_Chapters3-4_v6.pdf)
