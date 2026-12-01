from tkinter import *
from main import main
import design
from design import COLOURS


win = Tk()
win.config(width=800, height=700)
win.pack_propagate(False)
win.resizable(False, False)
win.title("Dr. Infinity")
win.eval('tk::PlaceWindow . center')

bg_image = PhotoImage(file='photos/start_page.png')
bg_label = Label(win, image=bg_image)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

def start_game(mode):
    game_win = Toplevel()
    game_win.config(background= COLOURS["background"], width=800, height=700)
    game_win.pack_propagate(False)
    #game_win.resizable(False, False)
    game_win.title("Dr. Infinity")

    bg_images = {
        1: PhotoImage(file='photos/level 1-5.png'),
        2: PhotoImage(file='photos/level 6-10.png'),
        3: PhotoImage(file='photos/level 11-14.png'),
        4: PhotoImage(file='photos/level 15-19.png'),
        5: PhotoImage(file='photos/level 20.png')

    }

    setattr(game_win, "bg_images", bg_images)
    bg_canvas = Canvas(game_win, highlightthickness=0, bd=0)
    bg_canvas.place(x=0, y=0, relwidth=1, relheight=1)
    bg_canvas.create_image(0, 0, image=bg_images[1], anchor="nw", tags="background")
    setattr(game_win, "bg_canvas", bg_canvas)

    main(game_win, mode)





    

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

title_lbl = Label(win, text="New Position")
design.style_title(title_lbl)
title_lbl.place(relx=0.5, rely=0.33, anchor="center")

story_btn = Button(win, text="Story", command=lambda: start_game("Story"))
design.style_button(story_btn)
story_btn.place(relx=0.5, rely=0.57, anchor="center")

win.config(menu = menubar)


    

win.mainloop()
