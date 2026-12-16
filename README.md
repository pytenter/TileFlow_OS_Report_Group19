# TileFlow OS · 第 19 组操作系统课程设计报告

**[查看第六版完整报告](preview/TileFlow_OS_Report_Group19.pdf)** · [只看第三、四章](preview/TileFlow_OS_Chapters3-4_v6.pdf) · [下载 LaTeX 工程 ZIP](https://github.com/pytenter/TileFlow_OS_Report_Group19/archive/refs/heads/main.zip)

[打开 LaTeX 主文件](main.tex) · [第三章源码](chapters/03-execution.tex) · [第四章源码](chapters/04-results.tex) · [帧时间与裁切坐标](frames/README.md)

本仓库收录 TileFlow OS 的英文课程设计报告。报告以图像分块处理为例，介绍 Linux 多进程协作、六种调度策略、自建文件系统和故障恢复，并给出运行步骤与实验结果。[系统实现和运行说明](https://github.com/genius-horse/tileflow-os)在项目仓库中。

## 第六版 · 第三章操作流程与第四章实验结果

全篇 **34 页**，含封面、评语页和 32 页正文，共 18 张矢量流程图、16 幅编号插图和 17 张表格。第三章增加 4 张操作流程图，第四章增加 6 张实验结果图解。两章均按每节一页编排。

准备演示时，可以先看第 18 页的双账户操作，再看第 23 页的故障重试。第 30 页用同一串访问记录解释了 FIFO 增加一个页框后，缺页次数为何从 9 次升到 10 次。

下表使用完整 PDF 的页码，从封面算起。点击图号可单独查看矢量图。第三、四章预览保留原页脚，可用 PDF 书签跳转。

| 章节 | PDF 页码 | 图号 | 图解内容 |
| --- | --- | --- | --- |
| 3.1 | 16 | [Diagram 9](diagrams/09-build.pdf) | 编译与五项测试 |
| 3.2 | 17 | [Diagram 10](diagrams/10-launch.pdf) | 新建或重用磁盘，再用两个账户连接服务 |
| 3.3 | 18 | [Diagram 11](diagrams/11-demo.pdf) | 双账户插入高优任务与派发观察 |
| 3.4 | 19 | [Diagram 12](diagrams/12-benchmark.pdf) | 判断调度对比的这一轮是否有效 |
| 4.1 | 20 | [Diagram 13](diagrams/13-state-transfer.pdf) | 增量更新与完整快照的实测大小 |
| 4.2 | 21 | [Diagram 14](diagrams/14-access.pdf) | 跨账户访问与未登录请求的返回结果 |
| 4.4 | 23 | [Diagram 15](diagrams/15-retries.pdf) | 两个图块从进程退出到重试保存的事件序列 |
| 4.8 | 27 | [Diagram 16](diagrams/16-disk-limits.pdf) | 写入图块与保存最终图片时磁盘写满的两条路径 |
| 4.11 | 30 | [Diagram 17](diagrams/17-fifo.pdf) | FIFO 的队列顺序、最后五次访问和累计缺页数 |
| 4.14 | 33 | [Diagram 18](diagrams/18-evidence.pdf) | 串行与并行输出的逐像素验证及其局限 |

第 4.11 节的流程图按先进先出顺序排列，最左边的页最早进入队列。绘图脚本根据正文中的 12 次访问计算命中与缺页。截图按物理槽位排列。

## 第四章视频截图

第四章保留原有 Figure 编号、表格数据和第五版新增的 13 帧视频截图。全篇使用 25 帧原始 PNG，不需要视频文件。下列页码从封面算起。

| 章节 | PDF 页码 | 视频时间 | 内容 |
| --- | --- | --- | --- |
| 4.8 | 27 | 02:57.5、03:01.0 | 整盘恢复的进行中与完成状态，左侧预览取自答辩材料 |
| 4.9 | 28 | 02:02.1、02:05.3、02:08.8 | Priority、SJF、MLFQ 三轮回放。各回放时间轴独立，表 16 数据来自另一组测试 |
| 4.10 | 29 | 01:40.81、01:40.84 | 第 29 次读取淘汰块 0，第 30 次读取出现首次命中差异 |
| 4.12 | 31 | 02:17.4、02:19.5、02:24.5、02:25.7 | 三线程死锁的回滚和结束，银行家算法下的分配与安全完成 |
| 4.13 | 32 | 02:37.6、02:37.7 | 空队列上的消费者等待和产品入队后的唤醒 |

[第四章](chapters/04-results.tex) 使用 `\sourceview` 显示原图的一部分。裁切参数按左、下、右、上顺序指定裁掉的边距，单位为 bp。`\viewlabel` 定义画面标题和来源，`\runrow` 并列显示行名、时刻与截图。所有裁切只影响排版。恢复和调度实验中的视频时间是录像内的位置，不是操作耗时。

## 前三章实机画面

前 3 章包含 **5 组实机画面**，共用到 12 帧视频截图。下表的 PDF 页码从封面算起，视频时间从本次演示录像开头算起。

| 章节 | PDF 页码 | 视频时间 | 观察重点 |
| --- | --- | --- | --- |
| [第 1 章 · 引言](chapters/01-introduction.tex) | 3 | 00:35.5–00:42.0 | 预览从普通任务 81 切到高优任务 83，随后回到任务 81 |
| [2.4 · 工作进程](chapters/02-implementation.tex) | 7 | 00:14.0–00:18.9 | 管理员终止一个工作进程后，只有第一个槽位的 PID 发生变化 |
| [2.9 · 故障恢复](chapters/02-implementation.tex) | 12 | 01:06.6–01:31.5 | 主服务重启后恢复四个工作进程，任务 85 保留 10 个图块并补算其余 20 个 |
| [2.12 · 运行监控](chapters/02-implementation.tex) | 15 | 01:07.2 | 同一帧中的四条进程时间线和两条就绪队列，可对照查看派发情况 |
| [3.2 · 启动服务](chapters/03-execution.tex) | 17 | 00:00.0–00:03.3 | 从三个账户中选择 Alice，进入调度台并找到运行样例的入口 |

这些截图来自一段约 3 分 7 秒的演示录像。[第 4 章](chapters/04-results.tex)还引用了其他答辩录像和独立验收测试。核对任务号、进程号和耗时时，请使用同一次运行的记录。

## 编译报告

**Overleaf**　下载并使用上方的工程 ZIP，在 Overleaf 中选择“新建项目 → 上传项目”。确认主文件为 `main.tex`，编译器为 **XeLaTeX**。若上传后多了一层目录，请在项目设置中选择该目录下的 `main.tex`。工程已包含所需截图和矢量图，编译时无需原视频或 Python。

**本地编译**　安装 TeX Live 或 MacTeX，进入 `main.tex` 所在目录，运行两次 XeLaTeX 以更新书签和正文总页数。

```sh
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

本地输出为 `main.pdf`。更新报告时，请同步替换 [完整报告预览](preview/TileFlow_OS_Report_Group19.pdf)。`preview/` 中的 PDF 仅供阅读，编译不依赖该目录。

预览版使用 Times New Roman 和宋体（Songti SC）。完整 TeX Live 环境会优先使用 TeX Gyre Termes 和 Fandol 宋体。字体不同可能使分页略有变化。

## 编辑指南

| 修改内容 | 文件与方法 |
| --- | --- |
| 封面信息 | [metadata.tex](metadata.tex) 管理组号、姓名、课程和日期。课程编号沿用原稿的空白栏，可在 `\newcommand{\courseID}{}` 的最后一对花括号中填写。 |
| 封面和评语页 | [frontmatter.tex](frontmatter.tex) 控制前两页。正文从第 1 页开始编号。 |
| 正文与表格 | [chapters/](chapters/) 按章节组织。`ReportTable` 的第一个参数是表题，正文表格自动编号。 |
| 视频关键帧 | [frames/README.md](frames/README.md) 记录时间点和裁切坐标。`\filmshot` 控制宽度、图片、裁切、英文标题和时间。 |
| 18 张矢量流程图 | [diagrams/](diagrams/) 保存成图。修改 [绘图源码](figure-source/render.py) 后按[绘制说明](figure-source/README.md)重新生成。图注由 `\processdiagram` 控制。 |
| 16 张原图和校标 | [figures/](figures/) 保存原始素材。第四章使用 `\captionof{figure}` 设置图注。 |
| 版式和页脚 | [layout.tex](layout.tex) 设置字体、页边距、图注与表格样式。更新内容后检查 `\clearpage` 前后的分页。 |

图表按 Diagram 1–18、Figure 1–16 和 Table 1–17 分别编号。视频画面用时间戳标识，保留原有图表引用。

[对照第四版](https://github.com/pytenter/TileFlow_OS_Report_Group19/tree/a45b3cf27f1381f1a2371af7c4ac760f9364285a)
