# TileFlow OS · 第 19 组课程设计报告

[查看报告 PDF](preview/TileFlow_OS_Report_Group19.pdf) · [LaTeX 主文件](main.tex) · [流程图绘制说明](figure-source/README.md)

## 在 Overleaf 中使用

1. 在 Overleaf 选择“新建项目”中的“上传项目”，直接上传 ZIP 文件。
2. 把主文件设为根目录的 `main.tex`，编译器选择 **XeLaTeX**。
3. 重新编译后即可预览、下载 PDF。封面课程编号沿用原稿的空白栏，按需填写。

## 新增流程图

第 2 章新增 8 张英文矢量图。流程图使用独立的 Diagram 编号，保留原有 Figure 1–16 和 Table 1–17。diagrams/ 已包含完整 PDF 插图，可直接在 Overleaf 使用 XeLaTeX 编译。

在 chapters/02-implementation.tex 中修改 \processdiagram 的图注。图形、颜色、箭头和图内文字在 figure-source/render.py 中编辑。重新生成方法见 figure-source/README.md。无需重新绘图也能编译报告。

## 页脚与表格

- 封面和教师评语页不显示页码。正文从第 1 页开始，右下角显示当前页与正文总页数，封面和评语页不计入总数。
- 页脚随 metadata.tex 中的课程名和组号更新。增删内容后需编译两次，刷新正文总页数。
- 正文中每张表的题名放在 ReportTable 的第一个参数里，编号自动生成。表格数据行之间用 \rowdivider 分隔。

## 修改报告

- metadata.tex 管理封面信息。将 \newcommand{\courseID}{} 的最后一对花括号填入课程编号即可。
- frontmatter.tex 包含学校封面和教师评语表。
- chapters/ 下的四个文件依次对应引言、实现、运行说明、实验结果。
- figures/ 保存校徽、校名和原稿中的 16 张插图。图注在对应章节的 \reportfigure 命令中修改。
- layout.tex 统一设置字体、页边距、表格、代码和图注样式。
- 表格内容可以直接在章节文件中修改。每行用 & 分列，用 \\ 换行，百分号写作 \%。
- 原稿按小节分页的地方使用了 \clearpage。增删较多内容时可以按需调整。

## 本地编译

使用带 XeLaTeX 的 TeX Live 或 MacTeX。在解压后的工程根目录运行两次下列命令，生成 main.pdf 并更新 PDF 书签。

    xelatex -interaction=nonstopmode -halt-on-error main.tex
    xelatex -interaction=nonstopmode -halt-on-error main.tex

预览版在 macOS 上使用 Times New Roman 和宋体（Songti SC）生成。完整 TeX Live 优先使用 TeX Gyre Termes 和 Fandol 宋体。精简安装可补装 tex-gyre、fandol 和 adobemapping。缺少相应字体时，工程会尝试使用系统已安装的 Times New Roman 以及宋体或 Noto Serif CJK SC 等中文字体，分页可能略有变化。部分 PDF 提取工具读取 Fandol 中文时会出现乱码，如需复制封面中文可直接从 metadata.tex 获取。
