from pathlib import Path
import random
import tkinter as tk

import pyjokes


WINDOW_TITLE = "Therapist For Broken Code"
DEFAULT_STATUS = "SESSION READY. PLEASE DESCRIBE THE TECHNICAL DRAMA."
DEFAULT_RESPONSE = (
    "Welcome to the clinic. Press the button that best describes your "
    "current relationship with Python."
)
DEFAULT_JOKE = "Your emergency recovery joke will appear here."
# `__file__` is the current Python file, so this builds a path to
# `assets/pixel-therapist.png` no matter where the project folder lives.
IMAGE_PATH = Path(__file__).parent / "assets" / "pixel-therapist.png"

COLORS = {
    "background": "#F3F1EA",
    "panel": "#FFFFFF",
    "ink": "#101010",
    "blue": "#4A90E2",
    "blue_dark": "#2F6FB2",
    "red": "#D94A4A",
    "red_dark": "#B93535",
}

PROBLEM_OPTIONS = {
    "It worked yesterday": [
        "Classic grief response. Your code is teaching you about impermanence.",
        "Yesterday's success is today's mystery. This is normal in the wild.",
        "Your project has entered its experimental jazz phase.",
    ],
    "My bug disappeared": [
        "A shy bug is still a bug. It is hiding because it enjoys power.",
        "You did not imagine it. The bug is simply gaslighting the whole team.",
        "Temporary silence from a bug is not closure.",
    ],
    "I fixed one thing and broke three": [
        "That is not failure. That is full-stack emotional redistribution.",
        "Your fix was brave. The side effects were more outgoing than expected.",
        "Three new bugs means the original bug now has friends.",
    ],
    "I am afraid to touch the code": [
        "Reasonable. Some files do have a haunted energy.",
        "Fear is data. The codebase may be communicating through vibes.",
        "You are not stuck. You are practicing respectful distance.",
    ],
    "The error message is rude": [
        "The machine lacks bedside manners. You may ignore its tone.",
        "An aggressive traceback is still just feedback with poor social skills.",
        "We do not internalize judgment from software.",
    ],
    "I have no idea why this works": [
        "You have encountered forbidden stability. Document it before it escapes.",
        "Understanding is optional. Shipping is sometimes an accident.",
        "This is a valid stage of the engineering lifecycle.",
    ],
}


def get_random_joke():
    """Return a joke, or a friendly fallback if pyjokes fails."""
    try:
        return pyjokes.get_joke()
    except Exception:
        return "No joke right now. Even the joke engine needs a support session."


def load_mascot_image():
    """Load the pixel mascot if the file exists."""
    if not IMAGE_PATH.exists():
        return None

    try:
        image = tk.PhotoImage(file=str(IMAGE_PATH))
        # The original PNG is large, so `subsample(6, 6)` shrinks it
        # down for the Tkinter window without editing the image file itself.
        return image.subsample(6, 6)
    except tk.TclError:
        return None


def update_session(problem_name):
    """Update the therapist response and joke for the selected coding problem."""
    # `problem_name` is the text from the button the user clicked.
    # We use that text as the key to find matching therapist responses.
    therapist_message = random.choice(PROBLEM_OPTIONS[problem_name])
    joke_text = get_random_joke()

    status_label.config(text=f"CURRENT CONCERN: {problem_name.upper()}")
    response_value.config(text=therapist_message)
    joke_value.config(text=joke_text)


def reset_session():
    """Restore the default screen text."""
    status_label.config(text=DEFAULT_STATUS)
    response_value.config(text=DEFAULT_RESPONSE)
    joke_value.config(text=DEFAULT_JOKE)


def create_problem_button(parent, problem_name, row, column):
    """Create one clear button for a coding problem."""
    button = tk.Button(
        parent,
        text=problem_name,
        font=("Helvetica", 11, "bold"),
        bg=COLORS["panel"],
        fg=COLORS["ink"],
        activebackground=COLORS["blue"],
        activeforeground=COLORS["panel"],
        relief="flat",
        bd=0,
        highlightthickness=3,
        highlightbackground=COLORS["ink"],
        padx=12,
        pady=12,
        wraplength=170,
        # The lambda lets each button remember its own problem name.
        command=lambda selected_problem=problem_name: update_session(selected_problem),
    )
    button.grid(row=row, column=column, padx=8, pady=8, sticky="nsew")


root = tk.Tk()
root.title(WINDOW_TITLE)
root.geometry("1080x760")
root.minsize(980, 720)
root.configure(bg=COLORS["background"])

main_frame = tk.Frame(root, bg=COLORS["background"])
main_frame.pack(fill="both", expand=True, padx=22, pady=22)
# `weight` controls how extra space is shared when the window grows.
main_frame.grid_columnconfigure(0, weight=3)
main_frame.grid_columnconfigure(1, weight=2)
main_frame.grid_rowconfigure(1, weight=1)

header_frame = tk.Frame(
    main_frame,
    bg=COLORS["panel"],
    highlightbackground=COLORS["ink"],
    highlightthickness=4,
)
header_frame.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 18))

badge_label = tk.Label(
    header_frame,
    text="DEBUGGING THERAPY UNIT v2026",
    font=("Helvetica", 10, "bold"),
    bg=COLORS["blue"],
    fg=COLORS["panel"],
    padx=10,
    pady=6,
)
badge_label.pack(anchor="w", padx=16, pady=(16, 8))

title_label = tk.Label(
    header_frame,
    text=WINDOW_TITLE,
    font=("Helvetica", 28, "bold"),
    bg=COLORS["panel"],
    fg=COLORS["ink"],
)
title_label.pack(anchor="w", padx=16)

intro_label = tk.Label(
    header_frame,
    text="A neo-brutalist safe space for developers who are one traceback away from interpretive dance.",
    font=("Helvetica", 12, "bold"),
    bg=COLORS["panel"],
    fg=COLORS["ink"],
    wraplength=920,
    justify="left",
)
intro_label.pack(anchor="w", padx=16, pady=(8, 16))

left_column = tk.Frame(main_frame, bg=COLORS["background"])
left_column.grid(row=1, column=0, sticky="nsew", padx=(0, 14))
left_column.grid_columnconfigure(0, weight=1)

right_column = tk.Frame(main_frame, bg=COLORS["background"])
right_column.grid(row=1, column=1, sticky="nsew")
right_column.grid_columnconfigure(0, weight=1)

status_card = tk.Frame(
    left_column,
    bg=COLORS["panel"],
    highlightbackground=COLORS["ink"],
    highlightthickness=4,
)
status_card.grid(row=0, column=0, sticky="ew", pady=(0, 14))

status_label = tk.Label(
    status_card,
    text=DEFAULT_STATUS,
    font=("Helvetica", 12, "bold"),
    bg=COLORS["panel"],
    fg=COLORS["ink"],
    wraplength=560,
    justify="left",
    padx=14,
    pady=14,
)
status_label.pack(fill="x")

problem_card = tk.Frame(
    left_column,
    bg=COLORS["panel"],
    highlightbackground=COLORS["ink"],
    highlightthickness=4,
)
problem_card.grid(row=1, column=0, sticky="ew", pady=(0, 14))
problem_card.grid_columnconfigure(0, weight=1)
problem_card.grid_columnconfigure(1, weight=1)

problem_title = tk.Label(
    problem_card,
    text="PICK YOUR PROGRAMMING CRISIS",
    font=("Helvetica", 14, "bold"),
    bg=COLORS["blue"],
    fg=COLORS["panel"],
    padx=12,
    pady=10,
)
problem_title.grid(row=0, column=0, columnspan=2, sticky="ew")

for index, problem_name in enumerate(PROBLEM_OPTIONS):
    # This turns one list of problems into a 2-column button layout.
    row = (index // 2) + 1
    column = index % 2
    create_problem_button(problem_card, problem_name, row, column)

response_card = tk.Frame(
    left_column,
    bg=COLORS["panel"],
    highlightbackground=COLORS["ink"],
    highlightthickness=4,
)
response_card.grid(row=2, column=0, sticky="ew", pady=(0, 14))

response_title = tk.Label(
    response_card,
    text="THERAPIST RESPONSE",
    font=("Helvetica", 14, "bold"),
    bg=COLORS["blue"],
    fg=COLORS["panel"],
    padx=12,
    pady=10,
)
response_title.pack(fill="x")

response_value = tk.Label(
    response_card,
    text=DEFAULT_RESPONSE,
    font=("Helvetica", 12),
    bg=COLORS["panel"],
    fg=COLORS["ink"],
    wraplength=560,
    justify="left",
    padx=16,
    pady=16,
)
response_value.pack(fill="x")

joke_card = tk.Frame(
    left_column,
    bg=COLORS["panel"],
    highlightbackground=COLORS["ink"],
    highlightthickness=4,
)
joke_card.grid(row=3, column=0, sticky="ew")

joke_title = tk.Label(
    joke_card,
    text="RECOVERY JOKE",
    font=("Helvetica", 14, "bold"),
    bg=COLORS["blue"],
    fg=COLORS["panel"],
    padx=12,
    pady=10,
)
joke_title.pack(fill="x")

joke_value = tk.Label(
    joke_card,
    text=DEFAULT_JOKE,
    font=("Helvetica", 12),
    bg=COLORS["panel"],
    fg=COLORS["ink"],
    wraplength=560,
    justify="left",
    padx=16,
    pady=16,
)
joke_value.pack(fill="x")

mascot_card = tk.Frame(
    right_column,
    bg=COLORS["panel"],
    highlightbackground=COLORS["ink"],
    highlightthickness=4,
)
mascot_card.grid(row=0, column=0, sticky="ew", pady=(0, 14))

mascot_title = tk.Label(
    mascot_card,
    text="ON-CALL PIXEL THERAPIST",
    font=("Helvetica", 14, "bold"),
    bg=COLORS["blue"],
    fg=COLORS["panel"],
    padx=12,
    pady=10,
)
mascot_title.pack(fill="x")

mascot_image = load_mascot_image()

if mascot_image is not None:
    # Keep a reference to the PhotoImage by storing it in a variable.
    # Without that, Tkinter can garbage-collect the image and it may vanish.
    mascot_label = tk.Label(
        mascot_card,
        image=mascot_image,
        bg=COLORS["panel"],
        padx=14,
        pady=14,
    )
    mascot_label.pack()
else:
    mascot_label = tk.Label(
        mascot_card,
        text="PIXEL THERAPIST IMAGE MISSING.\nEVEN THE CLIPBOARD IS WORRIED.",
        font=("Helvetica", 12, "bold"),
        bg=COLORS["panel"],
        fg=COLORS["ink"],
        padx=14,
        pady=40,
        justify="center",
    )
    mascot_label.pack(fill="x")

mascot_caption = tk.Label(
    mascot_card,
    text="Diagnosis: your bug may be emotionally attached to the codebase.",
    font=("Helvetica", 11, "bold"),
    bg=COLORS["panel"],
    fg=COLORS["ink"],
    wraplength=300,
    justify="center",
    padx=14,
    pady=0,
)
mascot_caption.pack(pady=(0, 16))

action_card = tk.Frame(
    right_column,
    bg=COLORS["panel"],
    highlightbackground=COLORS["ink"],
    highlightthickness=4,
)
action_card.grid(row=1, column=0, sticky="ew")

action_title = tk.Label(
    action_card,
    text="EMERGENCY BUTTON",
    font=("Helvetica", 14, "bold"),
    bg=COLORS["red"],
    fg=COLORS["panel"],
    padx=12,
    pady=10,
)
action_title.pack(fill="x")

action_text = tk.Label(
    action_card,
    text="If the debugging session becomes spiritually complicated, start over.",
    font=("Helvetica", 12),
    bg=COLORS["panel"],
    fg=COLORS["ink"],
    wraplength=300,
    justify="left",
    padx=16,
    pady=16,
)
action_text.pack(fill="x")

reset_button = tk.Button(
    action_card,
    text="NEW SESSION",
    font=("Helvetica", 12, "bold"),
    bg=COLORS["red_dark"],
    fg=COLORS["panel"],
    activebackground=COLORS["ink"],
    activeforeground=COLORS["panel"],
    relief="flat",
    bd=0,
    highlightthickness=3,
    highlightbackground=COLORS["ink"],
    padx=16,
    pady=12,
    command=reset_session,
)
reset_button.pack(padx=16, pady=(0, 16), fill="x")

root.mainloop()
