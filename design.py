
# ==========================================
# DR. INFINITY - DESIGN SHEET
# ==========================================

# COLOUR PALETTE
COLOURS = {
    # Main surfaces
    "background": "#0D0B14",       # Near-black
    "panel": "#191426",            # Dark violet
    "panel_light": "#241B38",      # Lighter violet

    # Accent colours
    "purple": "#7046A8",
    "blue": "#3976C9",
    "blue_light": "#75A9F5",
    "red": "#B84A68",
    "red_light": "#E16D86",

    # Text
    "text": "#E1DEED",
    "text_muted": "#A39BB9",
    "text_dark": "#0D0B14",

    # Interface details
    "border": "#44335F",
    "success": "#69B9A0",
}


# FONT SETTINGS
FONTS = {
    "title": ("Orbitron", 25, "bold"),
    "heading": ("Orbitron", 14, "bold"),
    "subheading": ("Rajdhani", 16, "bold"),
    "body": ("Rajdhani", 13),
    "button": ("Rajdhani", 13, "bold"),
    "small": ("Rajdhani", 10),
    "feedback": ("Rajdhani", 14, "bold"),
}


# BUTTON STYLES
BUTTON_STYLE = {
    "background": COLOURS["panel_light"],
    "foreground": COLOURS["text"],
    "font": FONTS["button"],
    "relief": "flat",
    "borderwidth": 0,
    "highlightthickness": 1,
    "highlightbackground": COLOURS["border"],
    "highlightcolor": COLOURS["blue_light"],
    "activebackground": COLOURS["blue"],
    "activeforeground": COLOURS["text"],
    "cursor": "hand2",
    "padx": 15,
    "pady": 8,
}


# LABEL STYLES
TITLE_STYLE = {
    "background": COLOURS["background"],
    "foreground": COLOURS["blue_light"],
    "font": FONTS["title"],
}

HEADING_STYLE = {
    "background": COLOURS["background"],
    "foreground": COLOURS["text"],
    "font": FONTS["heading"],
}

BODY_STYLE = {
    "background": COLOURS["background"],
    "foreground": COLOURS["text"],
    "font": FONTS["body"],
}

FEEDBACK_STYLE = {
    "background": COLOURS["background"],
    "foreground": COLOURS["success"],
    "font": FONTS["feedback"],
}


# FRAME STYLES
FRAME_STYLE = {
    "background": COLOURS["background"],
    "borderwidth": 0,
}

PANEL_STYLE = {
    "background": COLOURS["panel"],
    "borderwidth": 1,
    "relief": "solid",
    "highlightbackground": COLOURS["border"],
    "highlightthickness": 1,
}


# REUSABLE STYLING FUNCTIONS

def style_button(button):
    button.config(**BUTTON_STYLE)


def style_title(label):
    label.config(**TITLE_STYLE)


def style_heading(label):
    label.config(**HEADING_STYLE)


def style_body(label):
    label.config(**BODY_STYLE)


def style_feedback(label):
    label.config(**FEEDBACK_STYLE)


def style_frame(frame):
    frame.config(**FRAME_STYLE)


def style_panel(frame):
    frame.config(**PANEL_STYLE)
