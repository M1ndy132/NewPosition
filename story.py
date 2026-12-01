from tkinter import *
import random
import json
import levels.level1 as level1, levels.level2 as level2, levels.level3 as level3, levels.level4 as level4, levels.level5 as level5, levels.level6 as level6, levels.level7 as level7, levels.level8 as level8, levels.level9 as level9, levels.level10 as level10, levels.level11 as level11, levels.level12 as level12, levels.level13 as level13, levels.level14 as level14, levels.level15 as level15, levels.level16 as level16, levels.level17 as level17, levels.level18 as level18, levels.level19 as level19, levels.level20 as level20
import questionfile as qf
from design import COLOURS
import design

levels = [level1, level2, level3, level4, level5, level6, level7, level8, level9, level10,
          level11, level12, level13, level14, level15, level16, level17, level18, level19, level20]

SAVE_FILE = "saves.json"
save_name = ""

def load_saves():
    try:
        with open(SAVE_FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_progress(win):
    info_lbl_1 = Label(win, text="Markers tell us where we left off.")
    user_confirm_lbl = Label(win, text="Would you like to make a marker?")
    button_frame = Frame(win)

    design.style_heading(info_lbl_1)
    design.style_body(user_confirm_lbl)
    design.style_frame(button_frame)

    info_lbl_1.pack()
    user_confirm_lbl.pack()
    button_frame.pack()

    user_confirm_yes_btn = Button(button_frame, text="Yes", command=lambda: user_save_confirm(win, [info_lbl_1, user_confirm_lbl, button_frame], "Yes"))
    user_confirm_no_btn = Button(button_frame, text="No", command=lambda: user_save_confirm(win, [info_lbl_1, user_confirm_lbl, button_frame], "No"))

    design.style_button(user_confirm_yes_btn)
    design.style_button(user_confirm_no_btn)

    user_confirm_yes_btn.grid(row=0, column=0)
    user_confirm_no_btn.grid(row=0, column=1)

def get_text(frame, entry):
    save_name = entry.get()
    
    name = save_name
    level = current_level

    new_save = {
        name: {
            "level": level + 1
        } 
    }

    list_of_saves.append(new_save)

    with open(SAVE_FILE, "w") as f:
        json.dump(list_of_saves, f, indent=2)

    for widgit in frame.winfo_children():
        widgit.destroy()

    info_lbl_a = Label(frame, text=f"{save_name}: Saved Successfully")
    design.style_heading(info_lbl_a)
    info_lbl_a.pack()



def user_save_confirm(win, widgit_list, confirmation):
    global save_name
    win.after(500, lambda: widgit_destroy(widgit_list))
    confirm_frame = Frame(win)
    save_name_label = Label(confirm_frame)

    design.style_frame(confirm_frame)
    design.style_heading(save_name_label)

    confirm_frame.pack()
    save_name_label.pack()
    
    if confirmation == "Yes":
        save_name_label.config(text="Name the marker: ")
        entry_frame = Frame(confirm_frame)
        save_name_entry = Entry(entry_frame)
        entry_btn = Button(entry_frame, text="->", command=lambda: get_text(confirm_frame, save_name_entry))


        design.style_frame(entry_frame)
        design.style_button(entry_btn)

        
        entry_frame.pack()
        save_name_entry.grid(row=0, column=0)
        entry_btn.grid(row=0, column=1)
    else:
        win.after(1000, lambda: save_name_label.config(text="Seems the Time machine will be seeing some use."))
        win.after(5000, lambda: win.destroy())



        

def load_progress(save_name=None):
    try:
        with open(SAVE_FILE) as file:
            data = json.load(file)
    except FileNotFoundError:
        return 0

    if save_name is None:
        return 0

    for save in data:
        if save_name in save:
            return save[save_name]["level"]

    return 0


current_level = load_progress()

playing = False
question_count = 0

amplify_count = 0
dissipate_count = 0

cells_collected = 0

current_level_data = levels[current_level]
cells_to_be_collected = current_level_data.cells_to_be_collected
keywords = current_level_data.keywords
reactor_integrity = current_level_data.reactor_integrity

in_play_integrity = reactor_integrity

game_state = {
    "position": 0,
    "question count": question_count
}

stats_frame = None


list_of_saves = load_saves()

def next_level_confirm(win):
    confirmation_lbl = Label(win, text="Would you like to proceed to the next sector?")
    button_frame = Frame(win)
    confirm_yes_btn = Button(button_frame, text="Yes", command=lambda: begin_next_level_confirm(win, [confirmation_lbl, button_frame], "Yes"))
    confirm_no_btn = Button(button_frame, text="No", command=lambda: begin_next_level_confirm(win, [confirmation_lbl, button_frame], "No"))

    design.style_heading(confirmation_lbl)
    design.style_frame(button_frame)
    design.style_button(confirm_yes_btn)
    design.style_button(confirm_no_btn)

    confirmation_lbl.pack()
    button_frame.pack()
    confirm_yes_btn.grid(row=0, column=0)
    confirm_no_btn.grid(row=0, column=1)



def begin_next_level_confirm(win, widgit_list, confirmation):
    if confirmation == "No":
        win.after(1500, lambda: widgit_destroy(widgit_list))
        info_lbl_b = Label(win, text="Rest well. We can continue a next time.")
        design.style_heading(info_lbl_b)
        info_lbl_b.pack()
        win.after(3000, lambda: widgit_destroy([info_lbl_b]))    
        win.after(1500, lambda: save_progress(win))
    else:
        win.after(1500, lambda: next_level(win))
        
def begin_confirm(win, label, frame, confirmation):
    if confirmation == "Yes":
        label.config(text="May your calculations be true.")
        win.after(500, lambda: widgit_destroy([label, frame]))
        win.after(600, lambda: game_loop(win))
    else:
        label.config(text="We understand the burden is too heavy.")

def widgit_destroy(widgit_list):
    for widgit in widgit_list:
        widgit.destroy()

def display_narrative(win, section_title, story_text=""):
    canvas = win.bg_canvas
    canvas.delete("narrative")
    center_x = win.winfo_reqwidth() // 2

    canvas.create_text(
        center_x,
        180,
        text=section_title,
        fill=COLOURS["blue_light"],
        font=design.FONTS["title"],
        width=700,
        justify="center",
        tags="narrative",
    )
    if story_text:
        canvas.create_text(
            center_x,
            330,
            text=story_text,
            fill=COLOURS["text"],
            font=design.FONTS["body"],
            width=700,
            justify="center",
            tags="narrative",
        )

def next_level(win):
    global current_level, current_level_data, playing, keywords, question_count, cells_collected, cells_to_be_collected
    global level, reactor_integrity, amplify_count, dissipate_count, Question_type, in_play_integrity

    for widgit in win.winfo_children():
        if widgit is not win.bg_canvas:
            widgit.destroy()

    current_level += 1
    if current_level >= len(levels):
        display_narrative(win, "You've stabalized all the sectors!")
        #exit
    else:
        current_level_data = levels[current_level]
        keywords = current_level_data.keywords
        cells_to_be_collected = current_level_data.cells_to_be_collected
        reactor_integrity = current_level_data.reactor_integrity
        game_state["question count"] = 0
        cells_collected = 0
        amplify_count = 0
        dissipate_count = 0
        in_play_integrity = reactor_integrity
        display_narrative(
            win,
            current_level_data.section_title,
            current_level_data.story_text,
        )
        win.after(1000, lambda: game_loop(win))

def display_current_stats(win):
    global in_play_integrity, reactor_integrity, cells_collected, cells_to_be_collected, stats_frame

    stats_frame = Frame(win)

    reactor_int_lbl = Label(stats_frame, text=f"Reactor Integrity is at {in_play_integrity}/{reactor_integrity}")
    cells_col_lbl = Label(stats_frame, text=f"Cells collected: {cells_collected}/{cells_to_be_collected}")

    design.style_frame(stats_frame)
    design.style_body(reactor_int_lbl)
    design.style_body(cells_col_lbl)

    stats_frame.pack()
    reactor_int_lbl.pack()
    cells_col_lbl.pack()

def questions(win, question_type, position, keyword, movement_int):
    question_frame = Frame(win)
    question_lbl = Label(question_frame)

    design.style_frame(question_frame)
    design.style_body(question_lbl)

    answer_list = []

    for widgit in win.winfo_children():
        if isinstance(widgit, Button):
            widgit.destroy()

    button_frame = Frame(question_frame)

    answer_1_btn = Button(button_frame)
    answer_2_btn = Button(button_frame)
    answer_3_btn = Button(button_frame)

    design.style_frame(button_frame)
    design.style_button(answer_1_btn)
    design.style_button(answer_2_btn)
    design.style_button(answer_3_btn)


    # get question
    if question_type == "Regular":
        question_lbl.config(text=qf.get_question("Regular", position, keyword, movement_int))

        correct_answer, alt_answer_1, alt_answer_2 = answers("Regular", position, movement_int, keyword)
        answer_list.extend([correct_answer, alt_answer_1, alt_answer_2])
        """(f"Testing: {correct_answer, alt_answer_1, alt_answer_2}")"""

    
    elif question_type == "Unknown":
        question_lbl.config(text=qf.get_question("Unknown", position, keyword, movement_int))

        correct_answer, alt_answer_1, alt_answer_2 = answers("Unknown", position, movement_int, keyword)
        answer_list.extend([correct_answer, alt_answer_1, alt_answer_2])
        """print(f"Testing: {correct_answer, alt_answer_1, alt_answer_2}") """

    random.shuffle(answer_list)

    question_frame.pack()
    question_lbl.pack()

    button_frame.pack(fill="x", expand=True, padx=10, anchor="n")

    answer_1_btn.config(text=answer_list[0], command=lambda: check_answer(win, answer_list[0], question_type, position, keyword, movement_int))
    answer_2_btn.config(text=answer_list[1], command=lambda: check_answer(win, answer_list[1], question_type, position, keyword, movement_int))
    answer_3_btn.config(text=answer_list[2], command=lambda: check_answer(win, answer_list[2], question_type, position, keyword, movement_int))



    answer_1_btn.grid(row=0, column=0, padx=10, sticky='ews')
    answer_2_btn.grid(row=0, column=1, padx=10, sticky='ews')
    answer_3_btn.grid(row=0, column=2, padx=10, sticky='ews')
    

def answers(qtype, position, movement_int, keyword):
    if qtype == "Regular":
        keyword_master_list = [{"Key": "Boost", "Calculation": (position + movement_int)}, 
                           {"Key": "Drain", "Calculation": (position - movement_int)}, 
                           {"Key": "Amplify", "Calculation": (position * movement_int)}, 
                           {"Key": "Dissipate", "Calculation": round(position/movement_int, 1)}]
    elif qtype == "Unknown":
        keyword_master_list = [{"Key": "Boost", "Calculation": (position - movement_int)}, 
                                   {"Key": "Drain", "Calculation": (position + movement_int)}, 
                                   {"Key": "Amplify", "Calculation": round(position/movement_int, 1)}, 
                                   {"Key": "Dissipate", "Calculation":position * movement_int}]

    for key in keyword_master_list:
            if keyword == key["Key"]:
                correct_answer = key["Calculation"]

    wrong_keywords = [key for key in keyword_master_list if key["Key"] != keyword and key["Calculation"] != correct_answer] 

    
    alt_answer_1_keyword, alt_answer_2_keyword = random.sample(wrong_keywords, 2) 
    alt_answer_1 = alt_answer_1_keyword["Calculation"]
    alt_answer_2 = alt_answer_2_keyword["Calculation"]


    return correct_answer, alt_answer_1, alt_answer_2

def check_answer(win, answer, question_type, position, keyword, movement_int):
    global question_count, cells_collected, in_play_integrity
    new_position = answer
    correct_answer = answers(question_type, float(position), float(movement_int), keyword)[0]

    for widgit in win.winfo_children():
        if isinstance(widgit, Frame):
            widgit.destroy()

    ans_check_frame = Frame(win)
    message_lbl_1 = Label(ans_check_frame)
    message_lbl_2 = Label(ans_check_frame)

    design.style_frame(ans_check_frame)
    design.style_heading(message_lbl_1)
    design.style_heading(message_lbl_2)

    ans_check_frame.pack()



    if new_position == correct_answer:   #type: ignore
        message_lbl_1.config(text="You got it!")
        message_lbl_1.pack() 
        game_state["question count"] += 1
        cells_collected += 1
        game_state["position"] = answer
             
        
        if cells_collected == cells_to_be_collected:
            message_lbl_2.config(text="You've stabalized this sector of the reactor. A job well done.")
            message_lbl_2.pack()
            win.after(1200, lambda: next_level_confirm(win))
            
        else:
            win.after(1200, lambda: next_question(win, [message_lbl_1]))
        
        
    else:
        message_lbl_1.config(text=f"You missed it. The correct position was {correct_answer}") #type: ignore
        game_state["question count"] += 1
        in_play_integrity -= 1
        game_state["position"] = answer
        message_lbl_1.pack()

        if in_play_integrity == 0:
            message_lbl_2.config(text="The reactor has failed. It's over for us all.")
            message_lbl_2.pack()
        else:
            win.after(1200, lambda: next_question(win, [message_lbl_1]))



    

def next_question(win, widgit_list):
    widgit_destroy(widgit_list)
    game_loop(win)


def run_story(win, save_name=None):
    global playing, current_level, current_level_data
    global cells_to_be_collected, keywords, reactor_integrity
    global amplify_count, dissipate_count, question_count, in_play_integrity, cells_collected

    resumed = False
    if save_name:
        current_level = load_progress(save_name)
        current_level_data = levels[current_level]
        cells_to_be_collected = current_level_data.cells_to_be_collected
        keywords = current_level_data.keywords
        reactor_integrity = current_level_data.reactor_integrity
        in_play_integrity = reactor_integrity
        game_state["question count"] = 0
        cells_collected = 0
        amplify_count = 0
        dissipate_count = 0
        resumed = True

    for widgit in win.winfo_children():
        if widgit is not win.bg_canvas:
            widgit.destroy()

    display_narrative(
        win,
        current_level_data.section_title,
        current_level_data.story_text,
    )

    if not resumed:
        info_lbl = Label(win, text="Will you help us collect the energy cells?")
        button_frame = Frame(win)
        
        begin_yes_btn = Button(button_frame, text="Yes", command=lambda: begin_confirm(win, info_lbl, button_frame, "Yes"))
        begin_no_btn = Button(button_frame, text="No", command=lambda: begin_confirm(win, info_lbl, button_frame, "No"))

        design.style_heading(info_lbl)
        design.style_frame(button_frame)
        design.style_button(begin_yes_btn)
        design.style_button(begin_no_btn)

        info_lbl.pack()
        button_frame.pack()
        begin_yes_btn.grid(row=0, column=0)
        begin_no_btn.grid(row=0, column=1)  
    else:
        game_loop(win)

def game_loop(win):
        global playing, current_level, current_level_data
        global cells_to_be_collected, keywords, reactor_integrity
        global amplify_count, dissipate_count, question_count, in_play_integrity, cells_collected
        
        available_keywords = keywords.copy()

        if current_level_data.cells_to_be_collected <= 15:
            if amplify_count >= 3 and "Amplify" in available_keywords:
                available_keywords.remove("Amplify")

            if dissipate_count >= 3 and "Dissipate" in available_keywords:
                available_keywords.remove("Dissipate")
        else:
            if amplify_count >= 6 and "Amplify" in available_keywords:
                available_keywords.remove("Amplify")

            if dissipate_count >= 6 and "Dissipate" in available_keywords:
                available_keywords.remove("Dissipate")

        keyword = random.choice(available_keywords)

        movement_int_limited_range = [1, 2, 3, 4, 5, 10]
        
        if keyword == "Amplify":
            amplify_count += 1
            movement_int = random.choice(movement_int_limited_range)
        elif keyword == "Dissipate":
            dissipate_count += 1
            movement_int = random.choice(movement_int_limited_range)
        else:
            movement_int = random.randint(1, 10)

        Question_type = random.choice(current_level_data.Question_types)     

        if game_state["question count"] == 0:
            if Question_type == "Regular":
                game_state["position"] = random.randint(1, 10)
            elif Question_type == "Unknown":
                game_state["position"] = random.randint(30, 60)
                                                     
        display_current_stats(win)

        questions(win, Question_type, game_state["position"], keyword, movement_int)
        
    
