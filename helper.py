from tkinter import *
import design
from design import COLOURS


def _show_info(parent, title, text):
    info_win = Toplevel(parent)
    info_win.config(background=COLOURS["background"], width=600, height=440)
    info_win.pack_propagate(False)
    info_win.resizable(False, False)
    info_win.title(title)
    info_win.transient(parent)

    content = Frame(info_win, background=COLOURS["background"], padx=32, pady=28)
    content.pack(fill="both", expand=True)

    heading = Label(
        content,
        text=title,
        background=COLOURS["background"],
        foreground=COLOURS["blue_light"],
        font=design.FONTS["title"],
    )
    heading.pack(pady=(0, 20))

    body = Label(
        content,
        text=text,
        background=COLOURS["background"],
        foreground=COLOURS["text"],
        font=design.FONTS["body"],
        justify="left",
        wraplength=520,
        anchor="nw",
    )
    body.pack(fill="both", expand=True)

    close_button = Button(content, text="Close", command=info_win.destroy)
    design.style_button(close_button)
    close_button.pack(pady=(18, 0))

    info_win.bind("<Escape>", lambda event: info_win.destroy())
    return info_win


def how_to_play(parent):
    _show_info(
        parent,
        "How to Play",
        "Each question shows your current position and the transformation "
        "applied to an energy cell. Choose the answer showing the cell's "
        "new position.\n\n"
        "Regular rules: Boost adds, Drain subtracts, Amplify multiplies, "
        "and Dissipate divides (rounded to one decimal place).\n\n"
        "Unknown questions use altered rules: Boost subtracts, Drain adds, "
        "Amplify divides, and Dissipate multiplies.\n\n"
        "A correct answer collects the cell and becomes your next position. "
        "A wrong answer reduces Reactor Integrity. Collect all the cells "
        "to stabilize the sector."
    )


def show_history(parent):
    _show_info(
        parent,
        "History",
        "Dr. Infinity has disappeared, leaving the reactor unstable. Energy "
        "cells have scattered across the powerplant, and the reactor must be "
        "stabilized before the system collapses.\n\n"
        "As you progress, fragments of Dr. Infinity's journal reveal more "
        "about the changing energy cells and the patterns behind them."
    )


def show_who_we_are(parent):
    _show_info(
        parent,
        "Who We Are",
        "Dr. Infinity is an experimental learning project that explores "
        "mathematics as movement and answers as changes to the game world.\n\n"
        "The game combines arithmetic puzzles, level progression, and a "
        "narrative about stabilizing a reactor."
    )
