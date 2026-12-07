from tkinter import *
from main import main
from story import cancel_pending_callbacks, restart_game, restart_level
import design
from design import COLOURS
from helper import how_to_play, show_history, show_who_we_are
import sys
from pathlib import Path


win = Tk()
win.config(width=800, height=700)
win.pack_propagate(False)
win.resizable(False, False)
win.title("Dr. Infinity")
win.eval('tk::PlaceWindow . center')

root_is_closing = False


def close_root():
    global root_is_closing
    root_is_closing = True
    win.destroy()


def restore_root_when_game_closes(event, game_win):
    if event.widget is game_win and not root_is_closing:
        win.deiconify()
        win.lift()


win.protocol("WM_DELETE_WINDOW", close_root)

BUNDLE_DIR = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))


def asset_path(relative_path):
    return str(BUNDLE_DIR / relative_path)

bg_image = PhotoImage(file=asset_path("photos/start_page.png"))
start_canvas = Canvas(
    win,
    background=COLOURS["background"],
    highlightthickness=0,
    bd=0,
)
start_canvas.place(x=0, y=0, relwidth=1, relheight=1)
start_canvas.create_image(0, 0, image=bg_image, anchor="nw", tags="background")

def start_game(mode):
    game_win = Toplevel(win)
    game_win.config(background=COLOURS["background"], width=800, height=700)
    game_win.pack_propagate(False)
    game_win.resizable(False, False)
    game_win.title("Dr. Infinity")
    game_win.geometry("800x700")
    game_win.update_idletasks()
    x = (game_win.winfo_screenwidth() - 800) // 2
    y = (game_win.winfo_screenheight() - 700) // 2
    game_win.geometry(f"800x700+{x}+{y}")
    game_win.bind(
        "<Destroy>",
        lambda event: restore_root_when_game_closes(event, game_win),
        add="+",
    )

    bg_images = {
        1: PhotoImage(file=asset_path('photos/level 1-5.png')),
        2: PhotoImage(file=asset_path('photos/level 6-10.png')),
        3: PhotoImage(file=asset_path('photos/level 11-14.png')),
        4: PhotoImage(file=asset_path('photos/level 15-19.png')),
        5: PhotoImage(file=asset_path('photos/level 20.png'))

    }

    setattr(game_win, "bg_images", bg_images)
    bg_canvas = Canvas(
        game_win,
        background=COLOURS["background"],
        highlightthickness=0,
        bd=0,
    )
    bg_canvas.place(x=0, y=0, relwidth=1, relheight=1)
    bg_canvas.create_image(0, 0, image=bg_images[1], anchor="nw", tags="background")
    setattr(game_win, "bg_canvas", bg_canvas)

    game_menubar = Menu(game_win)
    game_file_menu = Menu(game_menubar, tearoff=0)
    game_file_menu.add_command(
        label="Restart Level",
        command=lambda: restart_level(game_win),
    )
    game_file_menu.add_command(
        label="Restart Game",
        command=lambda: restart_game(game_win),
    )
    game_file_menu.add_command(
        label="How to play",
        command= lambda: how_to_play(game_win)
    )
    game_file_menu.add_separator()
    game_file_menu.add_command(
        label="Back to Main Menu",
        command=lambda: back_to_main_menu(game_win),
    )
    game_menubar.add_cascade(label="File", menu=game_file_menu)
    add_info_menus(game_menubar, game_win)
    game_win.config(menu=game_menubar)
    setattr(game_win, "game_menubar", game_menubar)

    main(game_win, mode)
    win.iconify()
    game_win.deiconify()
    game_win.lift()
    game_win.focus_force()

def back_to_main_menu(game_win):
    cancel_pending_callbacks(game_win)
    game_win.destroy()

def add_info_menus(menubar, parent):
    help_menu = Menu(menubar, tearoff=0)
    help_menu.add_command(
        label="How to Play",
        command=lambda: how_to_play(parent),
    )
    menubar.add_cascade(label="Help", menu=help_menu)

    about_us_menu = Menu(menubar, tearoff=0)
    about_us_menu.add_command(
        label="History",
        command=lambda: show_history(parent),
    )
    about_us_menu.add_command(
        label="Who We Are",
        command=lambda: show_who_we_are(parent),
    )
    menubar.add_cascade(label="About Us", menu=about_us_menu)

menubar = Menu(win)

file_menu = Menu(menubar, tearoff=0)
file_menu.add_command(label="Start Story Mode", command=lambda: start_game("Story"))

menubar.add_cascade(label="File", menu=file_menu)

add_info_menus(menubar, win)

start_canvas.create_text(
    400,
    210,
    text="Dr. Infinity",
    fill=COLOURS["blue_light"],
    font=("Orbitron", 36, "bold"),
    tags="title",
)

story_btn = Button(win, text="Story", command=lambda: start_game("Story"))
design.style_button(story_btn)
story_btn.place(relx=0.5, rely=0.54, anchor="center")

endless_btn = Button(win, text="Endless (Coming Soon)", state=DISABLED)
design.style_button(endless_btn)
endless_btn.config(
    disabledforeground=COLOURS["text_muted"],
    cursor="arrow",
)
endless_btn.place(relx=0.5, rely=0.66, anchor="center")

win.config(menu = menubar)


    

win.mainloop()
