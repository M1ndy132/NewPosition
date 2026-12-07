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
AUTO_SAVE_NAME = "Autosave"
active_save_name = None
autosave_session_active = False

def schedule_callback(win, delay, callback):
    pending_callbacks = getattr(win, "story_after_ids", set())
    callback_id_holder = []

    def run_callback():
        pending_callbacks.discard(callback_id_holder[0])
        callback()

    callback_id = win.after(delay, run_callback)
    callback_id_holder.append(callback_id)
    pending_callbacks.add(callback_id)
    setattr(win, "story_after_ids", pending_callbacks)
    return callback_id

def cancel_pending_callbacks(win):
    pending_callbacks = getattr(win, "story_after_ids", set())
    for callback_id in tuple(pending_callbacks):
        win.after_cancel(callback_id)
    pending_callbacks.clear()

def load_saves():
    try:
        with open(SAVE_FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_progress(win):
    canvas = win.bg_canvas
    clear_canvas_controls(win)
    canvas.delete("gameplay", "prompt", "feedback", "save_prompt")
    canvas.create_text(
        win.winfo_reqwidth() // 2,
        500,
        text="Progress is saved automatically.\nWould you like to create a named marker?",
        fill=COLOURS["text"],
        font=design.FONTS["heading"],
        width=700,
        justify="center",
        tags="save_prompt",
    )
    show_canvas_buttons(
        win,
        [
            ("Yes", lambda: user_save_confirm(win, "Yes")),
            ("No", lambda: user_save_confirm(win, "No")),
        ],
    )

def get_text(win, entry):
    global active_save_name
    marker_name = entry.get().strip()
    canvas = win.bg_canvas

    if not marker_name or marker_name.casefold() == AUTO_SAVE_NAME.casefold():
        canvas.delete("save_error")
        error_text = "Enter a marker name." if not marker_name else "That name is reserved."
        canvas.create_text(
            win.winfo_reqwidth() // 2,
            545,
            text=error_text,
            fill=COLOURS["red_light"],
            font=design.FONTS["body"],
            tags="save_error",
        )
        return

    update_saved_levels([marker_name], current_level + 1)
    active_save_name = marker_name
    clear_canvas_controls(win)
    canvas.delete("save_prompt", "save_error")
    canvas.create_text(
        win.winfo_reqwidth() // 2,
        500,
        text=f"{marker_name}: Saved Successfully",
        fill=COLOURS["text"],
        font=design.FONTS["heading"],
        width=700,
        justify="center",
        tags="save_prompt",
    )

def update_saved_levels(save_names, completed_level):
    saves = load_saves()
    seen_names = set()

    for name in save_names:
        if not name or name in seen_names:
            continue
        seen_names.add(name)

        for saved_game in saves:
            if name in saved_game:
                saved_game[name]["level"] = completed_level
                break
        else:
            saves.append({name: {"level": completed_level}})

    with open(SAVE_FILE, "w") as file:
        json.dump(saves, file, indent=2)

    list_of_saves[:] = saves

def save_completed_level():
    global autosave_session_active

    save_names = [AUTO_SAVE_NAME]
    if active_save_name:
        save_names.append(active_save_name)
    update_saved_levels(save_names, current_level + 1)
    autosave_session_active = True

def user_save_confirm(win, confirmation):
    clear_canvas_controls(win)
    canvas = win.bg_canvas
    canvas.delete("save_prompt")
    
    if confirmation == "Yes":
        canvas.create_text(
            win.winfo_reqwidth() // 2,
            500,
            text="Name the marker:",
            fill=COLOURS["text"],
            font=design.FONTS["heading"],
            tags="save_prompt",
        )
        save_name_entry = Entry(canvas)
        entry_btn = Button(canvas, text="->", command=lambda: get_text(win, save_name_entry))
        design.style_button(entry_btn)

        center_x = win.winfo_reqwidth() // 2
        controls_y = win.winfo_reqheight() - 80
        canvas.create_window(
            center_x - 55,
            controls_y,
            window=save_name_entry,
            width=480,
            height=40,
            tags="canvas_control",
        )
        canvas.create_window(
            center_x + 250,
            controls_y,
            window=entry_btn,
            width=90,
            height=62,
            tags="canvas_control",
        )
        setattr(win, "canvas_controls", [save_name_entry, entry_btn])
    else:
        canvas.create_text(
            win.winfo_reqwidth() // 2,
            500,
            text="Seems the Time machine will be seeing some use.",
            fill=COLOURS["text"],
            font=design.FONTS["heading"],
            tags="save_prompt",
        )
        schedule_callback(win, 5000, win.destroy)



        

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

list_of_saves = load_saves()

def has_autosave():
    return any(
        name.casefold() == AUTO_SAVE_NAME.casefold()
        for saved_game in list_of_saves
        for name in saved_game
    )

def rename_autosave(save_name):
    name = save_name.strip()
    if not name:
        raise ValueError("Enter a name for the autosave.")
    if name.casefold() == AUTO_SAVE_NAME.casefold():
        raise ValueError("That name is reserved.")

    saves = load_saves()
    if any(
        existing_name.casefold() == name.casefold()
        for saved_game in saves
        for existing_name in saved_game
        if existing_name.casefold() != AUTO_SAVE_NAME.casefold()
    ):
        raise ValueError("A save with that name already exists.")

    for saved_game in saves:
        autosave_name = next(
            (
                existing_name
                for existing_name in saved_game
                if existing_name.casefold() == AUTO_SAVE_NAME.casefold()
            ),
            None,
        )
        if autosave_name is not None:
            progress = saved_game.pop(autosave_name)
            if not saved_game:
                saves.remove(saved_game)
            saves.append({name: progress})
            break
    else:
        raise ValueError("No autosave was found to rename.")

    with open(SAVE_FILE, "w") as file:
        json.dump(saves, file, indent=2)

    list_of_saves[:] = saves

def clear_canvas_controls(win):
    canvas = win.bg_canvas
    canvas.delete("canvas_control")
    for control in getattr(win, "canvas_controls", []):
        if control.winfo_exists():
            control.destroy()
    setattr(win, "canvas_controls", [])

def show_canvas_buttons(win, button_options):
    clear_canvas_controls(win)
    canvas = win.bg_canvas
    window_width = win.winfo_reqwidth()
    window_height = win.winfo_reqheight()
    margin = 20
    slot_width = (window_width - (2 * margin)) / len(button_options)
    buttons = []

    for index, (text, command) in enumerate(button_options):
        button = Button(canvas, text=text, command=command)
        design.style_button(button)
        canvas.create_window(
            margin + slot_width * (index + 0.5),
            window_height - 80,
            window=button,
            width=int(slot_width - 12),
            height=62,
            tags="canvas_control",
        )
        buttons.append(button)

    setattr(win, "canvas_controls", buttons)

def update_level_background(win):
    if current_level < 5:
        image_index = 1
    elif current_level < 10:
        image_index = 2
    elif current_level < 14:
        image_index = 3
    elif current_level < 19:
        image_index = 4
    else:
        image_index = 5

    win.bg_canvas.itemconfigure(
        "background",
        image=win.bg_images[image_index],
    )

def next_level_confirm(win):
    canvas = win.bg_canvas
    canvas.delete("gameplay", "prompt", "feedback")
    canvas.create_text(
        win.winfo_reqwidth() // 2,
        500,
        text="Would you like to proceed to the next sector?",
        fill=COLOURS["text"],
        font=design.FONTS["heading"],
        width=700,
        justify="center",
        tags=("gameplay", "prompt"),
    )
    show_canvas_buttons(
        win,
        [
            ("Yes", lambda: begin_next_level_confirm(win, "Yes")),
            ("No", lambda: begin_next_level_confirm(win, "No")),
        ],
    )

def begin_next_level_confirm(win, confirmation):
    if confirmation == "No":
        clear_canvas_controls(win)
        canvas = win.bg_canvas
        canvas.delete("prompt")
        if active_save_name:
            prompt_text = f"Progress saved to {active_save_name}."
        else:
            prompt_text = "Rest well. We can continue a next time."

        prompt_id = canvas.create_text(
            win.winfo_reqwidth() // 2,
            500,
            text=prompt_text,
            fill=COLOURS["text"],
            font=design.FONTS["heading"],
            width=700,
            justify="center",
            tags="prompt",
        )
        if active_save_name:
            schedule_callback(win, 1500, win.destroy)
        else:
            schedule_callback(win, 1200, lambda: canvas.delete(prompt_id))
            schedule_callback(win, 1500, lambda: save_progress(win))
    else:
        clear_canvas_controls(win)
        win.bg_canvas.delete("prompt")
        schedule_callback(win, 1500, lambda: next_level(win))
        
def begin_confirm(win, confirmation):
    canvas = win.bg_canvas
    if confirmation == "Yes":
        clear_canvas_controls(win)
        canvas.delete("prompt")
        prompt_id = canvas.create_text(
            win.winfo_reqwidth() // 2,
            500,
            text="May your calculations be true.",
            fill=COLOURS["text"],
            font=design.FONTS["heading"],
            tags="prompt",
        )
        schedule_callback(win, 500, lambda: canvas.delete(prompt_id))
        schedule_callback(win, 600, lambda: game_loop(win))
    else:
        canvas.delete("prompt")
        canvas.create_text(
            win.winfo_reqwidth() // 2,
            500,
            text="We understand the burden is too heavy.",
            fill=COLOURS["text"],
            font=design.FONTS["heading"],
            tags="prompt",
        )
        schedule_callback(win, 1000, win.destroy)

def display_narrative(win, section_title, story_text=""):
    canvas = win.bg_canvas
    canvas.delete("narrative")
    center_x = win.winfo_reqwidth() // 2

    canvas.create_text(
        center_x,
        65,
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
            180,
            text=story_text,
            fill=COLOURS["text"],
            font=design.FONTS["body"],
            width=740,
            justify="center",
            tags="narrative",
        )

def clear_level_screen(win):
    cancel_pending_callbacks(win)
    clear_canvas_controls(win)
    win.bg_canvas.delete(
        "gameplay",
        "prompt",
        "feedback",
        "save_prompt",
        "save_error",
        "save_selection",
        "narrative",
    )
    for widget in win.winfo_children():
        if widget not in (win.bg_canvas, getattr(win, "game_menubar", None)):
            widget.destroy()

def configure_current_level():
    global current_level_data, cells_to_be_collected, keywords, reactor_integrity

    current_level_data = levels[current_level]
    cells_to_be_collected = current_level_data.cells_to_be_collected
    keywords = current_level_data.keywords
    reactor_integrity = current_level_data.reactor_integrity

def reset_level_state():
    global cells_collected, in_play_integrity, amplify_count, dissipate_count, question_count

    cells_collected = 0
    in_play_integrity = reactor_integrity
    amplify_count = 0
    dissipate_count = 0
    question_count = 0
    game_state["question count"] = 0
    game_state["position"] = 0

def show_current_level(win, start_prompt=False, delay_before_game=0):
    clear_level_screen(win)
    update_level_background(win)

    if current_level >= len(levels):
        display_narrative(win, "You've stabalized all the sectors!")
        return

    display_narrative(
        win,
        current_level_data.section_title,
        current_level_data.story_text,
    )

    if start_prompt:
        win.bg_canvas.create_text(
            win.winfo_reqwidth() // 2,
            500,
            text="Will you help us collect the energy cells?",
            fill=COLOURS["text"],
            font=design.FONTS["heading"],
            tags=("gameplay", "prompt"),
        )
        show_canvas_buttons(
            win,
            [
                ("Yes", lambda: begin_confirm(win, "Yes")),
                ("No", lambda: begin_confirm(win, "No")),
            ],
        )
    elif delay_before_game:
        schedule_callback(win, delay_before_game, lambda: game_loop(win))
    else:
        game_loop(win)

def next_level(win):
    global current_level

    current_level += 1
    if current_level < len(levels):
        configure_current_level()
        reset_level_state()
    show_current_level(win, delay_before_game=1000)

def restart_level(win):
    global current_level

    if current_level >= len(levels):
        current_level = len(levels) - 1

    save_names = []
    if autosave_session_active or active_save_name:
        save_names.append(AUTO_SAVE_NAME)
    if active_save_name:
        save_names.append(active_save_name)
    if save_names:
        update_saved_levels(save_names, current_level)

    configure_current_level()
    reset_level_state()
    show_current_level(win)

def restart_game(win):
    global current_level, autosave_session_active

    current_level = 0
    save_names = [AUTO_SAVE_NAME]
    if active_save_name:
        save_names.append(active_save_name)
    update_saved_levels(save_names, 0)
    autosave_session_active = True
    configure_current_level()
    reset_level_state()
    show_current_level(win, start_prompt=True)

def display_current_stats(win):
    canvas = win.bg_canvas
    canvas.delete("stats")
    canvas.create_text(
        win.winfo_reqwidth() // 2,
        355,
        text=(
            f"Reactor Integrity is at {in_play_integrity}/{reactor_integrity}\n"
            f"Cells collected: {cells_collected}/{cells_to_be_collected}"
        ),
        fill=COLOURS["text"],
        font=design.FONTS["subheading"],
        justify="center",
        tags=("gameplay", "stats"),
    )

def questions(win, question_type, position, keyword, movement_int):
    canvas = win.bg_canvas
    canvas.delete("question", "feedback")
    clear_canvas_controls(win)
    answer_list = []

    if question_type == "Regular":
        question_text = qf.get_question("Regular", position, keyword, movement_int)
        correct_answer, alt_answer_1, alt_answer_2 = answers("Regular", position, movement_int, keyword)
        answer_list.extend([correct_answer, alt_answer_1, alt_answer_2])
    elif question_type == "Unknown":
        question_text = qf.get_question("Unknown", position, keyword, movement_int)
        correct_answer, alt_answer_1, alt_answer_2 = answers("Unknown", position, movement_int, keyword)
        answer_list.extend([correct_answer, alt_answer_1, alt_answer_2])
    else:
        raise ValueError(f"Unknown question type: {question_type}")

    random.shuffle(answer_list)
    canvas.create_text(
        win.winfo_reqwidth() // 2,
        475,
        text=question_text,
        fill=COLOURS["text"],
        font=design.FONTS["body"],
        width=740,
        justify="center",
        tags=("gameplay", "question"),
    )

    show_canvas_buttons(
        win,
        [
            (
                answer,
                lambda answer=answer: check_answer(
                    win, answer, question_type, position, keyword, movement_int
                ),
            )
            for answer in answer_list
        ],
    )

def answers(qtype, position, movement_int, keyword):
    if qtype == "Regular":
        keyword_master_list = [{"Key": "Boost", "Calculation": round(position + movement_int, 1)},
                           {"Key": "Drain", "Calculation": round(position - movement_int, 1)},
                           {"Key": "Amplify", "Calculation": round(position * movement_int, 1)},
                           {"Key": "Dissipate", "Calculation": round(position/movement_int, 1)}]
    elif qtype == "Unknown":
        keyword_master_list = [{"Key": "Boost", "Calculation": round(position - movement_int, 1)},
                                   {"Key": "Drain", "Calculation": round(position + movement_int, 1)},
                                   {"Key": "Amplify", "Calculation": round(position/movement_int, 1)}, 
                                   {"Key": "Dissipate", "Calculation": round(position * movement_int, 1)}]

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

    canvas = win.bg_canvas
    clear_canvas_controls(win)
    canvas.delete("stats", "question", "feedback")
    center_x = win.winfo_reqwidth() // 2

    if new_position == correct_answer:   #type: ignore
        canvas.create_text(
            center_x,
            455,
            text="You got it!",
            fill=COLOURS["success"],
            font=design.FONTS["feedback"],
            tags="feedback",
        )
        game_state["question count"] += 1
        cells_collected += 1
        game_state["position"] = round(answer, 1)
             
        
        if cells_collected == cells_to_be_collected:
            display_current_stats(win)
            canvas.create_text(
                center_x,
                500,
                text="You've stabalized this sector of the reactor. A job well done.",
                fill=COLOURS["text"],
                font=design.FONTS["heading"],
                width=740,
                justify="center",
                tags="feedback",
            )
            save_completed_level()
            schedule_callback(win, 1200, lambda: next_level_confirm(win))
            
        else:
            schedule_callback(win, 1200, lambda: next_question(win))
        
        
    else:
        canvas.create_text(
            center_x,
            455,
            text=f"You missed it. The correct position was {correct_answer}",
            fill=COLOURS["red_light"],
            font=design.FONTS["feedback"],
            width=740,
            justify="center",
            tags="feedback",
        ) #type: ignore
        game_state["question count"] += 1
        in_play_integrity -= 1
        game_state["position"] = round(answer, 1)

        if in_play_integrity == 0:
            canvas.create_text(
                center_x,
                500,
                text="The reactor has failed. It's over for us all.",
                fill=COLOURS["red_light"],
                font=design.FONTS["heading"],
                width=740,
                justify="center",
                tags="feedback",
            )
        else:
            schedule_callback(win, 1200, lambda: next_question(win))

def next_question(win):
    win.bg_canvas.delete("feedback")
    game_loop(win)


def run_story(win, save_name=None):
    global current_level, active_save_name, autosave_session_active

    if save_name:
        active_save_name = save_name
        current_level = load_progress(save_name)
        autosave_session_active = save_name.casefold() == AUTO_SAVE_NAME.casefold()
    else:
        active_save_name = None
        current_level = 0
        autosave_session_active = False

    if current_level < len(levels):
        configure_current_level()
        reset_level_state()

    show_current_level(win, start_prompt=not bool(save_name))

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
        
    
