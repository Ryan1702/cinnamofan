"""CinnamoFan 天空浅蓝白 视觉主题与字体常量."""

from pptx.dml.color import RGBColor
from pptx.util import Emu, Pt

# 设计画布：1280 x 720 px -> 13.333 x 7.5 in (12192000 x 6858000 EMU)
CANVAS_W = 1280
CANVAS_H = 720
SLIDE_W = Emu(12192000)
SLIDE_H = Emu(6858000)
EMU_PER_PX = 9525  # 1280 * 9525 = 12192000, 720 * 9525 = 6858000

MARGIN_X = 64
CONTENT_W = CANVAS_W - 2 * MARGIN_X

# macOS PowerPoint 零回落双字体（严格不加引号、不写字体栈）
F_CN = "Hiragino Sans GB"
F_CODE = "Menlo"


def px(v: float) -> Emu:
    return Emu(int(round(v * EMU_PER_PX)))


def pt(v: float) -> Pt:
    # 1280px = 960pt -> 1px = 0.75pt
    return Pt(v * 0.75)


def rgb(hex_str: str) -> RGBColor:
    h = hex_str.lstrip("#")
    return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


# 主色板
BG = "#F8FBFF"
WHITE = "#FFFFFF"
CARD_BORDER = "#D6E6F8"
LINE = "#DFECFB"
SKY_TINT = "#EBF4FF"

PRIMARY = "#4A90E2"
PRIMARY_DARK = "#2563EB"
PRIMARY_LIGHT = "#74B4FA"

TEXT = "#1B3550"
TEXT_SUB = "#526A85"
TEXT_MUTED = "#8FA3B8"

# 语义色调：fill / border / text / strong
TONES = {
    "sky": {
        "fill": "#EBF4FF",
        "border": "#B9D7FA",
        "text": "#2563EB",
        "strong": "#4A90E2",
    },
    "pink": {
        "fill": "#FDF0F6",
        "border": "#F5B7D2",
        "text": "#BE2E6B",
        "strong": "#E86CA0",
    },
    "mint": {
        "fill": "#ECFDF5",
        "border": "#A7F3D0",
        "text": "#047857",
        "strong": "#10B981",
    },
    "amber": {
        "fill": "#FFFBEB",
        "border": "#FDE68A",
        "text": "#B45309",
        "strong": "#F59E0B",
    },
    "violet": {
        "fill": "#F5F3FF",
        "border": "#DDD6FE",
        "text": "#6D28D9",
        "strong": "#8B5CF6",
    },
    "slate": {
        "fill": "#F1F5F9",
        "border": "#CBD5E1",
        "text": "#475569",
        "strong": "#64748B",
    },
    "white": {
        "fill": "#FFFFFF",
        "border": "#D6E6F8",
        "text": "#1B3550",
        "strong": "#4A90E2",
    },
}

# 浅色 macOS 风格代码面板配色
CODE_BG = "#F3F8FF"
CODE_HEADER = "#E5F0FD"
CODE_BORDER = "#CCE0F7"
CODE_HL = "#DCEBFF"
CODE_LN = "#8FA3B8"
CODE_TEXT = "#1B3550"
CODE_KW = "#2563EB"
CODE_TYPE = "#7C3AED"
CODE_COMMENT = "#0F766E"
CODE_STR = "#B45309"
CODE_NUM = "#BE2E6B"
CODE_PP = "#0284C7"
CODE_DOTS = ["#F497BE", "#FCD34D", "#6EE7B7"]
