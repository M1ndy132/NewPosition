from tkinter import *
from main import main
from story import restart_game, restart_level
import design
from design import COLOURS


win = Tk()
win.config(width=800, height=700)
win.pack_propagate(False)
win.resizable(False, False)
win.title("Dr. Infinity")
win.eval('tk::PlaceWindow . center')

bg_image = PhotoImage(file='photos/start_page.png')
start_canvas = Canvas(
    win,
    background=COLOURS["background"],
    highlightthickness=0,
    bd=0,
)
start_canvas.place(x=0, y=0, relwidth=1, relheight=1)
start_canvas.create_image(0, 0, image=bg_image, anchor="nw", tags="background")

def start_game(mode):
    game_win = Toplevel()
    game_win.config(background= COLOURS["background"], width=800, height=700)
    game_win.pack_propagate(False)
    game_win.resizable(False, False)
    game_win.title("Dr. Infinity")
    game_win.transient(win)

    game_win.update_idletasks()
    width = game_win.winfo_reqwidth()
    height = game_win.winfo_reqheight()
    x = (game_win.winfo_screenwidth() - width) // 2
    y = (game_win.winfo_screenheight() - height) // 2
    game_win.geometry(f"{width}x{height}+{x}+{y}")

    bg_images = {
        1: PhotoImage(file='photos/level 1-5.png'),
        2: PhotoImage(file='photos/level 6-10.png'),
        3: PhotoImage(file='photos/level 11-14.png'),
        4: PhotoImage(file='photos/level 15-19.png'),
        5: PhotoImage(file='photos/level 20.png')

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
    game_menubar.add_cascade(label="File", menu=game_file_menu)
    game_win.config(menu=game_menubar)

    main(game_win, mode)
    game_win.lift()





    

menubar = Menu(win)

file_menu = Menu(menubar, tearoff=0)
file_menu.add_command(label="Start Story Mode", command=lambda: start_game("Story"))
file_menu.add_command(label="Restart Game")

help_menu = Menu(menubar, tearoff=0)
help_menu.add_command(label="How to Play")
help_menu.add_command(label="Rules")
help_menu.add_command(label="Controls")

about_us_menu = Menu(menubar, tearoff=0)
about_us_menu.add_command(label="History")
about_us_menu.add_command(label="Who We Are")

menubar.add_cascade(label="File", menu=file_menu)
menubar.add_cascade(label="Help", menu=help_menu)
menubar.add_cascade(label="About Us", menu=about_us_menu)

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
