from __future__ import annotations

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle


ROOT = Path(__file__).resolve().parent
OUT_DIR = ROOT / "output" / "pdf"
OUT_DIR.mkdir(parents=True, exist_ok=True)

PHOTO = ROOT / "resume_photo.jpg"
OUT_FILE = OUT_DIR / "张梦雨_Agent实习版.pdf"


def register_fonts() -> None:
    pdfmetrics.registerFont(TTFont("NotoSansSC", r"C:/Windows/Fonts/NotoSansSC-VF.ttf"))
    pdfmetrics.registerFont(TTFont("SimHei", r"C:/Windows/Fonts/simhei.ttf"))


def pstyle(name: str, font: str, size: float, leading: float, color=colors.HexColor("#333333"), **kw):
    return ParagraphStyle(
        name=name,
        fontName=font,
        fontSize=size,
        leading=leading,
        textColor=color,
        spaceAfter=0,
        spaceBefore=0,
        **kw,
    )


TITLE_COLOR = colors.HexColor("#5b6882")
LINE_COLOR = colors.HexColor("#5b6882")
BG_DARK = colors.HexColor("#5b6882")

NAME_STYLE = pstyle("name", "SimHei", 28, 30, color=TITLE_COLOR)
SUB_STYLE = pstyle("sub", "NotoSansSC", 10.5, 14, color=colors.HexColor("#555555"))
INFO_STYLE = pstyle("info", "NotoSansSC", 11, 15, color=colors.HexColor("#3f3f3f"))
BODY_STYLE = pstyle("body", "NotoSansSC", 10.4, 15, color=colors.HexColor("#444444"))
BODY_BOLD = pstyle("body_bold", "SimHei", 10.4, 15, color=colors.HexColor("#444444"))
SECTION_STYLE = pstyle("section", "SimHei", 12.5, 15, color=colors.white)
SMALL_STYLE = pstyle("small", "NotoSansSC", 9.5, 13.2, color=colors.HexColor("#444444"))


def draw_para(c: canvas.Canvas, text: str, x: float, y_top: float, width: float, style: ParagraphStyle, gap: float = 0) -> float:
    para = Paragraph(text, style)
    _, h = para.wrap(width, 1000)
    para.drawOn(c, x, y_top - h)
    return y_top - h - gap


def draw_section(c: canvas.Canvas, title: str, y: float, page_width: float) -> float:
    left = 30
    label_w = 118
    label_h = 23
    c.setFillColor(BG_DARK)
    c.setStrokeColor(BG_DARK)
    c.setLineWidth(1)
    c.roundRect(left, y - label_h + 2, label_w, label_h, 0, stroke=0, fill=1)
    c.setFillColor(colors.white)
    c.rect(left + label_w - 10, y - label_h + 2, 10, label_h, stroke=0, fill=1)
    c.setFillColor(BG_DARK)
    c.setStrokeColor(BG_DARK)
    c.line(left + label_w, y - label_h / 2 + 3, page_width - 30, y - label_h / 2 + 3)
    para = Paragraph(title, SECTION_STYLE)
    para.wrapOn(c, label_w - 18, label_h)
    para.drawOn(c, left + 14, y - 18)
    return y - 34


def main() -> None:
    register_fonts()
    c = canvas.Canvas(str(OUT_FILE), pagesize=A4)
    page_w, page_h = A4

    # Background bars
    c.setFillColor(BG_DARK)
    c.rect(0, page_h - 16, page_w, 16, stroke=0, fill=1)
    c.rect(0, 0, page_w, 16, stroke=0, fill=1)

    # Header
    name = Paragraph("张梦雨", NAME_STYLE)
    name.wrapOn(c, 220, 40)
    name.drawOn(c, 36, page_h - 115)

    intent = Paragraph("求职意向：AI应用 / Agent / 大模型应用开发实习", SUB_STYLE)
    intent.wrapOn(c, 300, 20)
    intent.drawOn(c, 36, page_h - 141)

    c.setStrokeColor(LINE_COLOR)
    c.setLineWidth(1.2)
    left_line_x1 = 36
    left_line_x2 = 328
    y1 = page_h - 165
    y2 = page_h - 197
    c.line(left_line_x1, y1, left_line_x2, y1)
    c.line(left_line_x1, y2, left_line_x2, y2)
    c.line(left_line_x1, y1 - 32, left_line_x2, y1 - 32)

    info1 = Paragraph("生日：2004.07", INFO_STYLE)
    info2 = Paragraph("现居：无锡", INFO_STYLE)
    info3 = Paragraph("电话：13409300501", INFO_STYLE)
    info4 = Paragraph("邮箱：2368351242@qq.com", INFO_STYLE)
    info1.wrapOn(c, 120, 18); info1.drawOn(c, 40, page_h - 190)
    info2.wrapOn(c, 120, 18); info2.drawOn(c, 185, page_h - 190)
    info3.wrapOn(c, 145, 18); info3.drawOn(c, 40, page_h - 222)
    info4.wrapOn(c, 180, 18); info4.drawOn(c, 185, page_h - 222)

    # Photo
    c.drawImage(str(PHOTO), 438, page_h - 243, width=95, height=128, mask="auto")

    y = page_h - 280

    # Education
    y = draw_section(c, "教育背景", y, page_w)
    y = draw_para(
        c,
        "<font name='SimHei'>2023.09-2027.06</font>  商丘学院  人工智能（本科）",
        36,
        y,
        520,
        BODY_STYLE,
        gap=2,
    )
    y = draw_para(
        c,
        "主修课程：深度学习、数据分析与挖掘、计算机网络、操作系统、数据库原理、算法设计与分析、Python程序设计、数据结构、C语言程序设计。",
        36,
        y,
        520,
        SMALL_STYLE,
        gap=8,
    )

    # Projects
    y = draw_section(c, "项目实践", y, page_w)
    y = draw_para(
        c,
        "<font name='SimHei'>保险智能销售 Agent 系统（含 RAG）</font>：面向保险销售咨询、保费计算与合规校验场景，独立设计知识库检索、保费计算、行情获取、合规审查 4 类工具，统一 JSON I/O 与 Adapter 接口，新增工具接入成本降低 80%；实现支持 ReAct / Plan-Execute 的 Tool Router，结合分层上下文记忆、超时重试、失败降级与转人工兜底，形成完整工程闭环。",
        36,
        y,
        522,
        BODY_STYLE,
        gap=2,
    )
    y = draw_para(
        c,
        "通过意图识别与任务拆解，将“算 30 万保额 30 岁男性保费”拆解为查产品、算费率、做合规三步执行；对 docId、toolId、调用耗时埋点，项目试点后人工接待量下降 30%，平均响应时长缩短至 2s，工具调用成功率提升 15%，合规投诉率下降 90%。",
        36,
        y,
        522,
        SMALL_STYLE,
        gap=8,
    )
    y = draw_para(
        c,
        "<font name='SimHei'>基于 PyTorch 的 CIFAR-10 图像分类系统</font>：独立完成模型搭建、训练优化与部署流程，测试准确率 70%+；结合数据增强和正则化提升泛化能力，开发识别界面支持图片上传、实时识别与置信度展示。",
        36,
        y,
        522,
        SMALL_STYLE,
        gap=8,
    )

    # Practice
    y = draw_section(c, "校内实践", y, page_w)
    y = draw_para(c, "参与学院人工智能专业综合实训，完成 Python 编程、数据处理与机器学习模型实践。", 36, y, 522, SMALL_STYLE, gap=2)
    y = draw_para(c, "担任机器学习课程设计组员，参与 AI 分类项目开发，完成数据清洗、模型调试与报告撰写。", 36, y, 522, SMALL_STYLE, gap=2)
    y = draw_para(c, "参与校级计算机设计大赛与人工智能创新类竞赛，提升项目表达与团队协作能力。", 36, y, 522, SMALL_STYLE, gap=8)

    # Skills
    y = draw_section(c, "技能证书", y, page_w)
    y = draw_para(c, "语言技能：普通话二级甲等。", 36, y, 522, SMALL_STYLE, gap=1)
    y = draw_para(c, "专业技能：熟练使用 Python、SQL、C/C++ 基础；熟练运用 PyTorch、NumPy，可独立完成数据处理、模型训练、可视化分析与代码调试。", 36, y, 522, SMALL_STYLE, gap=1)
    y = draw_para(c, "办公技能：熟练使用 Excel、PPT、Word，熟悉 Git 与 Jupyter Notebook。", 36, y, 522, SMALL_STYLE, gap=8)

    # Self evaluation
    y = draw_section(c, "自我评价", y, page_w)
    y = draw_para(
        c,
        "具备编程与数据分析能力，能够独立完成从数据采集到模型训练的基础流程；善于快速学习新技术，动手实践能力强，具备良好的逻辑思维与团队协作意识，能够适应 AI 应用与 Agent 方向的实习工作。",
        36,
        y,
        522,
        SMALL_STYLE,
        gap=0,
    )

    c.showPage()
    c.save()
    print(OUT_FILE)


if __name__ == "__main__":
    main()

