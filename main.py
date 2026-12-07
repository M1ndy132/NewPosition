from tkinter import *
from tkinter import messagebox, simpledialog
from story import (
    has_autosave,
    levels,
    list_of_saves,
    rename_autosave,
    run_story,
)
import design

def run_story_save(win, save_name):
    run_story(win, save_name)

def start_new_session(win):
    if has_autosave():
        rename_existing_autosave = messagebox.askyesnocancel(
            "Autosave Found",
            "Starting a new session will overwrite the autosave. "
            "Would you like to rename it first?\n\n"
            "Choose No to continue without renaming.",
            parent=win,
        )
        if rename_existing_autosave is None:
            return

        if rename_existing_autosave:
            save_name = simpledialog.askstring(
                "Rename Autosave",
                "Enter a name for the autosave:",
                parent=win,
            )
            if save_name is None:
                return

            try:
                rename_autosave(save_name)
            except ValueError as error:
                messagebox.showerror(
                    "Could Not Rename Autosave",
                    str(error),
                    parent=win,
                )
                return

    run_story(win)

def main(win, mode):
    if mode == "Story":
        canvas = win.bg_canvas
        canvas.delete("save_selection")

        if list_of_saves:
            center_x = win.winfo_reqwidth() // 2
            canvas.create_text(
                center_x,
                65,
                text="Marker detected.",
                fill=design.COLOURS["blue_light"],
                font=design.FONTS["title"],
                tags="save_selection",
            )
            canvas.create_text(
                center_x,
                140,
                text="Here's a list of saved markers\nPress the marker you wish to teleport to:",
                fill=design.COLOURS["text"],
                font=design.FONTS["heading"],
                width=720,
                justify="center",
                tags="save_selection",
            )

            Button_list = []
            for n in range(len(list_of_saves)):
                for item in list_of_saves[n]:
                    saved_level = list_of_saves[n][item]["level"]
                    progress_text = (
                        "Complete"
                        if saved_level >= len(levels)
                        else f"Level {saved_level + 1}"
                    )
                    item_button = Button(
                        win,
                        text=f"{item}, {progress_text}",
                        command=lambda item=item: run_story_save(win, item),
                    )
                    Button_list.append(item_button)

            new_session_btn = Button(
                win,
                text="New Session",
                command=lambda: start_new_session(win),
            )
            Button_list.append(new_session_btn)

            if len(Button_list) == 1:
                button_positions = [430]
            else:
                spacing = min(95, 360 / (len(Button_list) - 1))
                button_positions = [
                    250 + index * spacing
                    for index in range(len(Button_list))
                ]

            for button, y_position in zip(Button_list, button_positions):
                design.style_button(button)
                button.place(relx=0.5, y=y_position, anchor="center")

        else:
            run_story(win)
    else:
        win.bg_canvas.delete("save_selection")
        win.bg_canvas.create_text(
            win.winfo_reqwidth() // 2,
            140,
            text="Unknown Mode",
            fill=design.COLOURS["text"],
            font=design.FONTS["heading"],
            tags="save_selection",
        )
