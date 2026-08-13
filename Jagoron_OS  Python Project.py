import hashlib
import json
import random
import tkinter as tk
from tkinter import messagebox, ttk

# ----------------------------------------------------------------------
# Config & Theme
# ----------------------------------------------------------------------
FILE = "climate.json"
SIDEBAR_WIDTH = 300  # Expanded for live stats + direct shortcuts

COLORS = {
    "bg": "#FFFFFF",           # main content area - clean white
    "surface": "#F2FAF5",      # card / panel - soft green-white
    "surface_alt": "#E1F2E8",  # hover / secondary state
    "sidebar": "#F5FAF7",      # sidebar background
    "primary": "#2F9E68",      # leaf green - primary actions / active nav
    "primary_dark": "#1F7A4D",
    "accent": "#146C43",       # deep green - emphasis text / figures
    "success": "#2F9E68",      # correct answers
    "danger": "#D64545",       # incorrect answers (used sparingly)
    "text": "#12261C",
    "muted": "#5F7C6C",
    "border": "#CFE6DA",
    "white": "#FFFFFF",
}

FONTS = {
    "title": ("Segoe UI", 36, "bold"),
    "h1": ("Segoe UI", 24, "bold"),
    "h2": ("Segoe UI", 16, "bold"),
    "body": ("Segoe UI", 12),
    "small": ("Segoe UI", 10),
    "button": ("Segoe UI", 11, "bold"),
    "icon": ("Segoe UI Emoji", 24),
}

LESSONS = [
    (
        "Climate Change",
        "Climate change means long-term changes in temperature "
        "and weather patterns.",
    ),
    (
        "Greenhouse Effect",
        "Greenhouse gases trap heat in Earth's atmosphere and "
        "keep the planet warm.",
    ),
    (
        "Global Warming",
        "Global warming is the long-term increase in Earth's "
        "average surface temperature.",
    ),
    (
        "Plastic Pollution",
        "Plastic waste can remain in the environment for many "
        "years and harm ecosystems.",
    ),
    (
        "Renewable Energy",
        "Solar, wind and hydropower are renewable sources of energy.",
    ),
    (
        "Energy Conservation",
        "Saving electricity reduces energy demand and can "
        "reduce emissions.",
    ),
    (
        "Air Pollution",
        "Air pollution can come from vehicles, industries and "
        "burning fossil fuels.",
    ),
    (
        "Water Pollution",
        "Waste and chemicals can contaminate rivers, lakes and oceans.",
    ),
    (
        "Food Waste",
        "Food waste uses land, water and energy and can create "
        "methane in landfills.",
    ),
    (
        "Sustainable Living",
        "Small changes in daily habits can reduce environmental impact.",
    ),
]

QUIZ = [
    (
        "What is climate change?",
        [
            "Long-term changes in climate",
            "Only daily weather",
            "Only winter",
            "Only rainfall",
        ],
        0,
    ),
    (
        "Which gas is a major greenhouse gas?",
        ["Oxygen", "Carbon dioxide", "Helium", "Neon"],
        1,
    ),
    (
        "Which is renewable energy?",
        ["Coal", "Oil", "Solar energy", "Diesel"],
        2,
    ),
    (
        "What can reduce plastic pollution?",
        [
            "Using reusable products",
            "Using more plastic",
            "Throwing plastic into rivers",
            "Burning plastic",
        ],
        0,
    ),
    (
        "Which activity can reduce transport emissions?",
        [
            "Walking",
            "Driving alone",
            "Leaving an engine running",
            "Using more fuel",
        ],
        0,
    ),
    (
        "Why is food waste harmful?",
        [
            "It saves resources",
            "It wastes resources",
            "It cleans water",
            "It reduces waste",
        ],
        1,
    ),
    (
        "What can reduce electricity waste?",
        [
            "Leaving devices on",
            "Turning off unused devices",
            "Using more electricity",
            "Leaving chargers plugged in",
        ],
        1,
    ),
    (
        "Which protects forests?",
        [
            "Uncontrolled deforestation",
            "Forest protection",
            "Burning forests",
            "Illegal logging",
        ],
        1,
    ),
    (
        "Which is environmentally friendly transport?",
        ["Walking", "Driving alone", "Flying short distances", "Idling a car"],
        0,
    ),
    (
        "What does recycling help reduce?",
        ["Waste", "Oxygen", "Rain", "Sunlight"],
        0,
    ),
    (
        "What is global warming?",
        [
            "Long-term warming of Earth",
            "One hot day",
            "One cold day",
            "Daily rainfall",
        ],
        0,
    ),
    (
        "Which produces renewable electricity?",
        ["Wind", "Coal", "Petrol", "Diesel"],
        0,
    ),
    (
        "What can happen when food decomposes in landfills?",
        [
            "Methane can be produced",
            "Oxygen is created",
            "Plastic disappears",
            "Water becomes cleaner",
        ],
        0,
    ),
    (
        "Which action saves water?",
        [
            "Fixing leaks",
            "Leaving taps running",
            "Wasting clean water",
            "Ignoring leaks",
        ],
        0,
    ),
    (
        "What is air pollution?",
        [
            "Harmful substances in air",
            "Clean oxygen",
            "Rainwater",
            "Sunlight",
        ],
        0,
    ),
    (
        "Which activity can increase CO2 emissions?",
        [
            "Burning fossil fuels",
            "Walking",
            "Planting trees",
            "Using solar energy",
        ],
        0,
    ),
    (
        "Why are trees important?",
        [
            "They absorb carbon dioxide",
            "They produce plastic",
            "They increase waste",
            "They create fossil fuels",
        ],
        0,
    ),
    (
        "What is sustainable living?",
        [
            "Using resources responsibly",
            "Wasting resources",
            "Increasing pollution",
            "Creating unnecessary waste",
        ],
        0,
    ),
    (
        "What can reduce household energy use?",
        [
            "Efficient appliances",
            "Leaving lights on",
            "Leaving computers running",
            "Using unnecessary electricity",
        ],
        0,
    ),
    (
        "What is one way to reduce climate impact?",
        [
            "Reduce unnecessary emissions",
            "Increase fossil fuel use",
            "Waste more food",
            "Use more single-use plastic",
        ],
        0,
    ),
]


def calc_plastic(v):
    if v == 0:
        rows = [("Bottles Recorded", "0")]
        tip = "No single-use plastic used today. Great choice!"
        points = 5
        return rows, tip, points

    rows = [("Bottles Recorded", f"{v:.0f}")]
    tip = "Switch to a reusable bottle next time."
    points = 0
    return rows, tip, points


def calc_electronics(hours):
    energy = hours * 0.05
    co2 = energy * 0.4
    rows = [
        ("Idle Hours", f"{hours:.1f}"),
        ("Energy Wasted", f"{energy:.2f} kWh"),
        ("CO2 Estimate", f"{co2:.2f} kg"),
    ]
    tip = "Unplug devices when not in use."
    points = 0
    return rows, tip, points


def calc_transport(miles):
    co2 = miles * 0.404
    rows = [
        ("Distance", f"{miles:.1f} mi"),
        ("CO2 Estimate", f"{co2:.2f} kg"),
    ]
    tip = "Walk, cycle, carpool, or take transit when you can."
    points = 0
    return rows, tip, points


def calc_food(waste):
    methane = waste * 0.0005
    rows = [
        ("Food Waste", f"{waste:.0f} g"),
        ("Methane Potential", f"{methane:.3f} kg"),
    ]
    tip = "Plan meals ahead and compost scraps."
    points = 0
    return rows, tip, points


TRACKERS = [
    {
        "key": "plastic_bottles",
        "icon": "🧪",
        "title": "Plastic Tracker",
        "prompt": "Single-use plastic bottles used today:",
        "is_float": False,
        "calc": calc_plastic,
    },
    {
        "key": "idle_hours",
        "icon": "🔌",
        "title": "Electronics Tracker",
        "prompt": "Unused electronics plugged in for how many hours?",
        "is_float": True,
        "calc": calc_electronics,
    },
    {
        "key": "miles_driven",
        "icon": "🚗",
        "title": "Transport Tracker",
        "prompt": "Miles driven alone:",
        "is_float": True,
        "calc": calc_transport,
    },
    {
        "key": "food_waste",
        "icon": "🍽️",
        "title": "Food Waste Tracker",
        "prompt": "Food waste in grams:",
        "is_float": True,
        "calc": calc_food,
    },
]

TEMP_LEVELS = [
    (
        0,
        "At or below reference",
        "No additional warming indicated versus the reference "
        "temperature.",
        "Keep reducing unnecessary energy use and waste.",
    ),
    (
        1,
        "Low increase",
        "Can contribute to shifts in ecosystems and weather patterns.",
        "Reduce energy waste, plastic use, and unnecessary "
        "vehicle emissions.",
    ),
    (
        2,
        "Moderate increase",
        "Raises risk to ecosystems, water resources, and communities.",
        "Reduce emissions, conserve resources, support cleaner energy.",
    ),
    (
        float("inf"),
        "High increase",
        "Raises risk of heat stress, drought, and ecosystem damage.",
        "Strong emission cuts and adaptation action become critical.",
    ),
]

NAV_ITEMS = [
    ("dashboard", "🏠  Overview Dashboard"),
    ("learning", "📚  Climate Lessons"),
    ("actions", "🌱  Eco Trackers"),
    ("quiz", "📝  Take Quiz"),
    ("progress", "📊  Detailed Metrics"),
]

# ----------------------------------------------------------------------
# Data Layer
# ----------------------------------------------------------------------
def hash_password(raw):
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def new_user():
    return {
        "password_hash": "",
        "eco_points": 0,
        "lessons_completed": [],
        "quiz_score": 0,
        "quiz_high_score": 0,
        "quiz_completed": False,
        "eco_actions": {
            "plastic_bottles": 0,
            "idle_hours": 0,
            "miles_driven": 0,
            "food_waste": 0,
            "temperature_records": [],
        },
    }


def load_data():
    try:
        with open(FILE, "r") as f:
            loaded = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        loaded = {}
    loaded.setdefault("users", {})
    return loaded


def save_data():
    with open(FILE, "w") as f:
        json.dump(data, f, indent=2)


def user_data():
    return data["users"][current_user]


data = load_data()
current_user = ""
quiz_index = 0
quiz_score = 0
quiz_order = []
quiz_answers = []
option_buttons = []

sidebar_frame = None
content_scroll_canvas = None
content_frame = None
nav_buttons = {}

# ----------------------------------------------------------------------
# Application Window Setup
# ----------------------------------------------------------------------
root = tk.Tk()
root.title("Jagoron OS - Climate Dashboard")


def maximize_window():
    try:
        root.state("zoomed")
    except tk.TclError:
        try:
            root.attributes("-zoomed", True)
        except tk.TclError:
            root.geometry("1280x800")


maximize_window()
root.configure(bg=COLORS["bg"])

style = ttk.Style()
style.theme_use("clam")
style.configure(
    "Eco.Horizontal.TProgressbar",
    troughcolor=COLORS["surface_alt"],
    background=COLORS["primary"],
    bordercolor=COLORS["surface_alt"],
    lightcolor=COLORS["primary"],
    darkcolor=COLORS["primary"],
    thickness=12,
)
style.configure(
    "Eco.Vertical.TScrollbar",
    troughcolor=COLORS["bg"],
    background=COLORS["border"],
    bordercolor=COLORS["bg"],
    arrowcolor=COLORS["muted"],
)


# ----------------------------------------------------------------------
# UI Helper Functions
# ----------------------------------------------------------------------
def clear_screen():
    for widget in root.winfo_children():
        widget.destroy()


def clear_content():
    if content_frame:
        for widget in content_frame.winfo_children():
            widget.destroy()


def heading(parent, text, size="h1"):
    label = tk.Label(
        parent,
        text=text,
        font=FONTS[size],
        bg=parent["bg"],
        fg=COLORS["text"],
    )
    label.pack(pady=(20, 6))
    return label


def subtext(parent, text, color=None):
    label = tk.Label(
        parent,
        text=text,
        font=FONTS["body"],
        bg=parent["bg"],
        fg=color or COLORS["muted"],
        wraplength=700,
        justify="center",
    )
    label.pack(pady=4)
    return label


def card(parent, text, fg=None, font=None):
    outer = tk.Frame(
        parent,
        bg=COLORS["surface"],
        highlightbackground=COLORS["border"],
        highlightthickness=1,
    )
    outer.pack(pady=10, padx=40, fill="x")

    label = tk.Label(
        outer,
        text=text,
        font=font or FONTS["body"],
        bg=COLORS["surface"],
        fg=fg or COLORS["text"],
        wraplength=650,
        justify="left",
        padx=24,
        pady=18,
    )
    label.pack(fill="x")
    return label


def render_table(parent, rows, value_color=None):
    """Renders a Metric | Value table for tracker & metric results."""
    table = tk.Frame(
        parent,
        bg=COLORS["surface"],
        highlightbackground=COLORS["border"],
        highlightthickness=1,
    )
    table.pack(pady=10, padx=40, fill="x")

    header = tk.Frame(table, bg=COLORS["primary"])
    header.pack(fill="x")

    header_label = tk.Label(
        header,
        text="METRIC",
        font=FONTS["small"],
        bg=COLORS["primary"],
        fg=COLORS["white"],
        anchor="w",
        padx=20,
        pady=8,
    )
    header_label.pack(side="left")

    header_value = tk.Label(
        header,
        text="VALUE",
        font=FONTS["small"],
        bg=COLORS["primary"],
        fg=COLORS["white"],
        anchor="e",
        padx=20,
        pady=8,
    )
    header_value.pack(side="right")

    for i, (label_text, value_text) in enumerate(rows):
        row_bg = COLORS["surface"] if i % 2 == 0 else COLORS["surface_alt"]

        row = tk.Frame(table, bg=row_bg)
        row.pack(fill="x")

        row_label = tk.Label(
            row,
            text=label_text,
            font=FONTS["body"],
            bg=row_bg,
            fg=COLORS["muted"],
            anchor="w",
            padx=20,
            pady=10,
        )
        row_label.pack(side="left")

        row_value = tk.Label(
            row,
            text=value_text,
            font=FONTS["h2"],
            bg=row_bg,
            fg=value_color or COLORS["accent"],
            anchor="e",
            padx=20,
            pady=10,
        )
        row_value.pack(side="right")

    return table


def action_button(parent, text, command, primary=True, width=28, state="normal"):
    bg_color = COLORS["primary"] if primary else COLORS["surface_alt"]
    fg_color = COLORS["white"] if primary else COLORS["text"]
    active_bg = COLORS["primary_dark"] if primary else COLORS["border"]
    active_fg = COLORS["white"] if primary else COLORS["text"]

    button = tk.Button(
        parent,
        text=text,
        command=command,
        width=width,
        height=2,
        font=FONTS["button"],
        bg=bg_color,
        fg=fg_color,
        activebackground=active_bg,
        activeforeground=active_fg,
        disabledforeground=COLORS["muted"],
        relief="flat",
        bd=0,
        cursor="hand2",
        state=state,
    )
    return button


def styled_entry(parent, width=15):
    entry = tk.Entry(
        parent,
        font=FONTS["h2"],
        width=width,
        justify="center",
        bg=COLORS["surface_alt"],
        fg=COLORS["text"],
        insertbackground=COLORS["text"],
        relief="flat",
        bd=6,
        highlightbackground=COLORS["border"],
        highlightcolor=COLORS["primary"],
        highlightthickness=1,
    )
    return entry


def parse_number(raw, allow_float):
    try:
        value = float(raw) if allow_float else int(raw)
    except ValueError:
        return None
    return value if value >= 0 else None


def progress_bar(parent, value, maximum=100, length=450):
    bar = ttk.Progressbar(
        parent,
        style="Eco.Horizontal.TProgressbar",
        length=length,
        maximum=maximum,
        value=value,
    )
    bar.pack(pady=(2, 4))
    return bar


def nav_card(parent, icon, title, subtitle, command, width=220, height=130):
    """Clickable 1-click execution tile for options."""
    frame = tk.Frame(
        parent,
        bg=COLORS["surface"],
        width=width,
        height=height,
        cursor="hand2",
        highlightbackground=COLORS["border"],
        highlightthickness=1,
    )
    frame.pack_propagate(False)

    icon_lbl = tk.Label(
        frame,
        text=icon,
        font=FONTS["icon"],
        bg=COLORS["surface"],
        fg=COLORS["primary"],
    )
    icon_lbl.pack(pady=(14, 2))

    title_lbl = tk.Label(
        frame,
        text=title,
        font=FONTS["h2"],
        bg=COLORS["surface"],
        fg=COLORS["text"],
    )
    title_lbl.pack()

    sub_lbl = tk.Label(
        frame,
        text=subtitle,
        font=FONTS["small"],
        bg=COLORS["surface"],
        fg=COLORS["muted"],
    )
    sub_lbl.pack(pady=(2, 0))

    widgets = (frame, icon_lbl, title_lbl, sub_lbl)

    def on_enter(_e):
        for w in widgets:
            w.config(bg=COLORS["surface_alt"])

    def on_leave(_e):
        for w in widgets:
            w.config(bg=COLORS["surface"])

    for w in widgets:
        w.bind("<Button-1>", lambda _e: command())
        w.bind("<Enter>", on_enter)
        w.bind("<Leave>", on_leave)

    return frame


def back_link(parent, text, command):
    """Small text-style back button used at the top of sub-pages."""
    button = tk.Button(
        parent,
        text=text,
        font=FONTS["small"],
        bg=COLORS["bg"],
        fg=COLORS["muted"],
        activebackground=COLORS["bg"],
        activeforeground=COLORS["text"],
        bd=0,
        relief="flat",
        cursor="hand2",
        command=command,
    )
    button.pack(anchor="w", padx=40, pady=(16, 0))
    return button


# ----------------------------------------------------------------------
# Login & Registration Views
# ----------------------------------------------------------------------
def user_selection():
    clear_screen()
    heading(root, "JAGORON OS", "title")
    subtext(root, "Enter a username to sign in or create an account")

    entry = styled_entry(root, width=22)
    entry.pack(pady=16)
    entry.focus_set()

    def submit(_event=None):
        name = entry.get().strip()
        if not name:
            messagebox.showerror(
                "Username required", "Please enter a username."
            )
            return
        if name in data["users"]:
            login_screen(name)
        else:
            register_screen(name)

    entry.bind("<Return>", submit)

    continue_btn = action_button(root, "Continue", submit, width=22)
    continue_btn.pack(pady=10)

    existing = sorted(data["users"].keys())
    if not existing:
        return

    subtext(root, "Or select an existing profile:")
    chip_frame = tk.Frame(root, bg=COLORS["bg"])
    chip_frame.pack(pady=10)

    for i, name in enumerate(existing[:8]):
        chip = tk.Button(
            chip_frame,
            text=name,
            command=lambda n=name: login_screen(n),
            font=FONTS["small"],
            bg=COLORS["surface_alt"],
            fg=COLORS["text"],
            activebackground=COLORS["primary"],
            activeforeground=COLORS["white"],
            relief="flat",
            bd=0,
            padx=12,
            pady=6,
            cursor="hand2",
        )
        chip.grid(row=i // 4, column=i % 4, padx=5, pady=5)


def login_screen(name):
    clear_screen()
    heading(root, f"Welcome back, {name}", "h1")
    subtext(root, "Enter your password to continue")

    pw_entry = styled_entry(root, width=22)
    pw_entry.config(show="•")
    pw_entry.pack(pady=16)
    pw_entry.focus_set()

    def submit(_event=None):
        pw = pw_entry.get()
        stored_hash = data["users"][name].get("password_hash", "")
        if not stored_hash or hash_password(pw) != stored_hash:
            messagebox.showerror(
                "Incorrect password",
                "The password you entered is incorrect.",
            )
            pw_entry.delete(0, "end")
            return
        login(name)

    pw_entry.bind("<Return>", submit)

    login_btn = action_button(root, "Log In", submit, width=22)
    login_btn.pack(pady=10)

    back_link(root, "← Back", user_selection)


def register_screen(name):
    clear_screen()
    heading(root, "Create Your Account", "h1")
    subtext(
        root,
        f"Username: {name}   •   Choose a password to protect "
        "your dashboard",
    )

    pw_entry = styled_entry(root, width=22)
    pw_entry.config(show="•")
    pw_entry.pack(pady=(16, 8))

    subtext(root, "Confirm password")

    pw_confirm = styled_entry(root, width=22)
    pw_confirm.config(show="•")
    pw_confirm.pack(pady=8)
    pw_entry.focus_set()

    def submit(_event=None):
        pw = pw_entry.get()
        pw2 = pw_confirm.get()
        if len(pw) < 4:
            messagebox.showerror(
                "Weak password",
                "Password must be at least 4 characters.",
            )
            return
        if pw != pw2:
            messagebox.showerror("Mismatch", "Passwords do not match.")
            return
        data["users"][name] = new_user()
        data["users"][name]["password_hash"] = hash_password(pw)
        save_data()
        login(name)

    pw_confirm.bind("<Return>", submit)

    create_btn = action_button(root, "Create Account", submit, width=22)
    create_btn.pack(pady=10)

    back_link(root, "← Back", user_selection)


def login(name):
    global current_user
    current_user = name
    build_shell()


# ----------------------------------------------------------------------
# Persistent Shell: Dashboard (Left) + Scrollable Options (Right)
# ----------------------------------------------------------------------
def build_shell():
    clear_screen()
    global sidebar_frame, content_scroll_canvas, content_frame

    # Left Panel: Live Dashboard
    sidebar_frame = tk.Frame(root, bg=COLORS["sidebar"], width=SIDEBAR_WIDTH)
    sidebar_frame.pack(side="left", fill="y")
    sidebar_frame.pack_propagate(False)

    divider = tk.Frame(root, bg=COLORS["primary"], width=2)
    divider.pack(side="left", fill="y")

    # Right Panel: Scrollable Content & Options Area
    container = tk.Frame(root, bg=COLORS["bg"])
    container.pack(side="left", fill="both", expand=True)

    content_scroll_canvas = tk.Canvas(
        container, bg=COLORS["bg"], highlightthickness=0
    )

    scrollbar = ttk.Scrollbar(
        container,
        orient="vertical",
        style="Eco.Vertical.TScrollbar",
        command=content_scroll_canvas.yview,
    )

    content_frame = tk.Frame(content_scroll_canvas, bg=COLORS["bg"])

    def on_content_configure(_e):
        bbox = content_scroll_canvas.bbox("all")
        content_scroll_canvas.configure(scrollregion=bbox)

    content_frame.bind("<Configure>", on_content_configure)

    canvas_window = content_scroll_canvas.create_window(
        (0, 0), window=content_frame, anchor="nw"
    )

    def on_canvas_configure(event):
        content_scroll_canvas.itemconfig(canvas_window, width=event.width)

    content_scroll_canvas.bind("<Configure>", on_canvas_configure)
    content_scroll_canvas.configure(yscrollcommand=scrollbar.set)

    content_scroll_canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    show_section("dashboard")


def render_left_dashboard():
    """Live persistent dashboard rendered on the left sidebar."""
    for widget in sidebar_frame.winfo_children():
        widget.destroy()

    person = user_data()

    # App & User Profile Header
    app_label = tk.Label(
        sidebar_frame,
        text="JAGORON OS",
        font=FONTS["h2"],
        bg=COLORS["sidebar"],
        fg=COLORS["accent"],
    )
    app_label.pack(pady=(20, 2), padx=20, anchor="w")

    user_label = tk.Label(
        sidebar_frame,
        text=f"👤 {current_user}",
        font=FONTS["body"],
        bg=COLORS["sidebar"],
        fg=COLORS["muted"],
    )
    user_label.pack(padx=20, anchor="w")

    # Eco Points Badge
    points_card = tk.Frame(
        sidebar_frame,
        bg=COLORS["primary"],
        padx=12,
        pady=8,
    )
    points_card.pack(fill="x", padx=20, pady=(10, 12))

    points_label = tk.Label(
        points_card,
        text=f"★ {person['eco_points']} Eco Points",
        font=FONTS["button"],
        bg=COLORS["primary"],
        fg=COLORS["white"],
    )
    points_label.pack(anchor="w")

    # Dynamic Progress Summary
    lessons_done = len(person["lessons_completed"])
    lesson_pct = (lessons_done / len(LESSONS)) * 100
    quiz_pct = (person["quiz_score"] / len(QUIZ)) * 100

    metrics_frame = tk.Frame(sidebar_frame, bg=COLORS["sidebar"])
    metrics_frame.pack(fill="x", padx=20, pady=(0, 10))

    lesson_label = tk.Label(
        metrics_frame,
        text=f"Lessons: {lessons_done}/{len(LESSONS)} ({lesson_pct:.0f}%)",
        font=FONTS["small"],
        bg=COLORS["sidebar"],
        fg=COLORS["text"],
    )
    lesson_label.pack(anchor="w")

    lesson_bar = ttk.Progressbar(
        metrics_frame,
        style="Eco.Horizontal.TProgressbar",
        length=240,
        maximum=100,
        value=lesson_pct,
    )
    lesson_bar.pack(pady=(2, 6))

    quiz_label = tk.Label(
        metrics_frame,
        text=f"Quiz High Score: {person['quiz_score']}/{len(QUIZ)}",
        font=FONTS["small"],
        bg=COLORS["sidebar"],
        fg=COLORS["text"],
    )
    quiz_label.pack(anchor="w")

    quiz_bar = ttk.Progressbar(
        metrics_frame,
        style="Eco.Horizontal.TProgressbar",
        length=240,
        maximum=100,
        value=quiz_pct,
    )
    quiz_bar.pack(pady=(2, 6))

    divider = tk.Frame(sidebar_frame, bg=COLORS["border"], height=1)
    divider.pack(fill="x", padx=20, pady=6)

    # Main Navigation Section
    nav_title = tk.Label(
        sidebar_frame,
        text="NAVIGATION",
        font=FONTS["small"],
        bg=COLORS["sidebar"],
        fg=COLORS["muted"],
    )
    nav_title.pack(padx=20, anchor="w", pady=(4, 2))

    nav_buttons.clear()
    for key, label in NAV_ITEMS:
        btn = tk.Button(
            sidebar_frame,
            text=label,
            anchor="w",
            font=FONTS["body"],
            bg=COLORS["sidebar"],
            fg=COLORS["text"],
            activebackground=COLORS["surface_alt"],
            activeforeground=COLORS["text"],
            relief="flat",
            bd=0,
            padx=20,
            pady=8,
            cursor="hand2",
            command=lambda k=key: show_section(k),
        )
        btn.pack(fill="x")
        nav_buttons[key] = btn

    # 1-Click Trackers Quick Launch Section
    quick_title = tk.Label(
        sidebar_frame,
        text="1-CLICK TRACKERS",
        font=FONTS["small"],
        bg=COLORS["sidebar"],
        fg=COLORS["muted"],
    )
    quick_title.pack(padx=20, anchor="w", pady=(12, 2))

    quick_frame = tk.Frame(sidebar_frame, bg=COLORS["sidebar"])
    quick_frame.pack(fill="x", padx=16)

    for tracker in TRACKERS:
        short_title = tracker["title"].replace(" Tracker", "")
        label_text = f"{tracker['icon']} {short_title}"

        quick_btn = tk.Button(
            quick_frame,
            text=label_text,
            anchor="w",
            font=FONTS["small"],
            bg=COLORS["surface_alt"],
            fg=COLORS["text"],
            activebackground=COLORS["primary"],
            activeforeground=COLORS["white"],
            relief="flat",
            bd=0,
            padx=12,
            pady=5,
            cursor="hand2",
            command=lambda cfg=tracker: render_tracker(cfg),
        )
        quick_btn.pack(fill="x", pady=2)

    temp_btn = tk.Button(
        quick_frame,
        text="🌡️ Temp Impact",
        anchor="w",
        font=FONTS["small"],
        bg=COLORS["surface_alt"],
        fg=COLORS["text"],
        activebackground=COLORS["primary"],
        activeforeground=COLORS["white"],
        relief="flat",
        bd=0,
        padx=12,
        pady=5,
        cursor="hand2",
        command=render_temperature,
    )
    temp_btn.pack(fill="x", pady=2)

    # Footer Action
    switch_btn = tk.Button(
        sidebar_frame,
        text="⇄  Switch User",
        command=user_selection,
        anchor="w",
        font=FONTS["small"],
        bg=COLORS["sidebar"],
        fg=COLORS["muted"],
        activebackground=COLORS["surface_alt"],
        activeforeground=COLORS["text"],
        relief="flat",
        bd=0,
        padx=20,
        pady=10,
        cursor="hand2",
    )
    switch_btn.pack(fill="x", side="bottom")


def set_active_nav(active_key):
    for key, btn in nav_buttons.items():
        if not btn.winfo_exists():
            continue
        if key == active_key:
            btn.config(bg=COLORS["primary"], fg=COLORS["white"])
        else:
            btn.config(bg=COLORS["sidebar"], fg=COLORS["text"])


def show_section(name):
    """Central router to update active panel & workspace views."""
    render_left_dashboard()
    set_active_nav(name)
    clear_content()

    if name == "dashboard":
        render_dashboard_options()
    elif name == "learning":
        render_learning()
    elif name == "actions":
        render_actions()
    elif name == "quiz":
        start_quiz()
    elif name == "progress":
        render_progress()

    content_scroll_canvas.yview_moveto(0)


# ----------------------------------------------------------------------
# Right-Side Workspaces
# ----------------------------------------------------------------------
def render_dashboard_options():
    """All options visible on the right workspace for 1-click execution."""
    person = user_data()
    heading(content_frame, f"Welcome, {current_user}", "h1")
    subtext(
        content_frame,
        "Select any action below for instant 1-click execution:",
    )

    # Section 1: Main Workspaces
    grid1 = tk.Frame(content_frame, bg=COLORS["bg"])
    grid1.pack(pady=10)

    lessons_sub = f"{len(person['lessons_completed'])}/{len(LESSONS)} complete"
    quiz_sub = f"Best: {person['quiz_score']}/{len(QUIZ)}"

    cards1 = [
        (
            "📚",
            "Climate Lessons",
            lessons_sub,
            lambda: show_section("learning"),
        ),
        (
            "🌱",
            "Eco Trackers",
            "Log daily activities",
            lambda: show_section("actions"),
        ),
        (
            "📝",
            "Climate Quiz",
            quiz_sub,
            lambda: show_section("quiz"),
        ),
        (
            "📊",
            "My Metrics",
            "View overall progress",
            lambda: show_section("progress"),
        ),
    ]

    for i, (icon, title, sub, cmd) in enumerate(cards1):
        c = nav_card(grid1, icon, title, sub, cmd)
        c.grid(row=i // 2, column=i % 2, padx=10, pady=10)

    # Section 2: Direct 1-Click Trackers
    heading(content_frame, "Direct Eco Trackers", "h2")
    grid2 = tk.Frame(content_frame, bg=COLORS["bg"])
    grid2.pack(pady=10)

    tracker_items = []
    for t in TRACKERS:
        entry = (
            t["icon"],
            t["title"],
            "Log value",
            lambda cfg=t: render_tracker(cfg),
        )
        tracker_items.append(entry)
    tracker_items.append(
        ("🌡️", "Temp Effect", "Calculate shift", render_temperature)
    )

    for i, (icon, title, sub, cmd) in enumerate(tracker_items):
        c = nav_card(grid2, icon, title, sub, cmd, width=180, height=120)
        c.grid(row=0, column=i, padx=6, pady=6)


# ----------------------------------------------------------------------
# Climate Learning Options
# ----------------------------------------------------------------------
def render_learning():
    person = user_data()
    heading(content_frame, "Climate Learning Options", "h1")

    done_count = len(person["lessons_completed"])
    subtext(
        content_frame,
        f"Click any lesson below to view details "
        f"({done_count}/{len(LESSONS)} Completed)",
    )

    for i, lesson in enumerate(LESSONS, 1):
        done = lesson[0] in person["lessons_completed"]
        label = f"✓  {lesson[0]}" if done else f"{i}.  {lesson[0]}"
        btn = action_button(
            content_frame,
            label,
            lambda l=lesson: render_lesson_detail(l),
            primary=not done,
            width=48,
        )
        btn.pack(pady=4)


def render_lesson_detail(lesson):
    clear_content()
    title, description = lesson

    back_link(
        content_frame, "← Back to Lessons", lambda: show_section("learning")
    )

    heading(content_frame, title, "h1")
    card(content_frame, description, font=FONTS["body"])

    person = user_data()
    already_done = title in person["lessons_completed"]

    def complete():
        p = user_data()
        if title not in p["lessons_completed"]:
            p["lessons_completed"].append(title)
            p["eco_points"] += 5
            save_data()
            render_left_dashboard()
            messagebox.showinfo(
                "Lesson Completed", "You earned +5 Eco Points!"
            )
        render_lesson_detail(lesson)

    label = "Completed ✓" if already_done else "Mark as Completed (+5 pts)"
    state = "disabled" if already_done else "normal"

    complete_btn = action_button(
        content_frame,
        label,
        complete,
        width=30,
        state=state,
    )
    complete_btn.pack(pady=10)


# ----------------------------------------------------------------------
# Eco Actions Workspaces
# ----------------------------------------------------------------------
def render_actions():
    heading(content_frame, "Eco Actions & Trackers", "h1")
    subtext(
        content_frame, "Choose a tracker option to log your daily impact:"
    )

    grid = tk.Frame(content_frame, bg=COLORS["bg"])
    grid.pack(pady=16)

    items = []
    for t in TRACKERS:
        entry = (
            t["icon"],
            t["title"],
            "Log today's value",
            lambda c=t: render_tracker(c),
        )
        items.append(entry)
    items.append(
        (
            "🌡️",
            "Temperature Effect",
            "Check climate impact",
            render_temperature,
        )
    )

    for i, (icon, title, sub, cmd) in enumerate(items):
        c = nav_card(grid, icon, title, sub, cmd)
        c.grid(row=i // 2, column=i % 2, padx=12, pady=12)


def render_tracker(cfg):
    clear_content()

    back_link(
        content_frame, "← Back to Trackers", lambda: show_section("actions")
    )

    heading(content_frame, cfg["title"], "h1")
    subtext(content_frame, cfg["prompt"])

    entry = styled_entry(content_frame)
    entry.pack(pady=14)

    result_holder = tk.Frame(content_frame, bg=COLORS["bg"])
    result_holder.pack(fill="x")

    def submit():
        value = parse_number(entry.get(), cfg["is_float"])
        if value is None:
            messagebox.showerror(
                "Invalid Entry", "Please enter a valid positive number."
            )
            return

        person = user_data()
        person["eco_actions"][cfg["key"]] += value
        rows, tip, points = cfg["calc"](value)
        person["eco_points"] += points
        save_data()
        render_left_dashboard()

        for w in result_holder.winfo_children():
            w.destroy()

        render_table(result_holder, rows)

        tip_label = tk.Label(
            result_holder,
            text=f"💡 {tip}",
            font=FONTS["body"],
            bg=COLORS["bg"],
            fg=COLORS["muted"],
            wraplength=650,
            justify="left",
        )
        tip_label.pack(padx=40, pady=(4, 4), anchor="w")

        if points:
            points_label = tk.Label(
                result_holder,
                text=f"+{points} Eco Points earned!",
                font=FONTS["button"],
                bg=COLORS["bg"],
                fg=COLORS["primary"],
            )
            points_label.pack(padx=40, pady=(2, 14), anchor="w")

    save_btn = action_button(content_frame, "Save Entry", submit, width=20)
    save_btn.pack(pady=10)


def render_temperature():
    clear_content()

    back_link(
        content_frame, "← Back to Actions", lambda: show_section("actions")
    )

    heading(content_frame, "Temperature & Climate Effect", "h1")
    subtext(content_frame, "Current temperature (°C):")

    current_entry = styled_entry(content_frame)
    current_entry.pack(pady=6)

    subtext(content_frame, "Reference temperature (°C):")

    reference_entry = styled_entry(content_frame)
    reference_entry.pack(pady=6)

    result_holder = tk.Frame(content_frame, bg=COLORS["bg"])
    result_holder.pack(fill="x")

    def calculate():
        try:
            current = float(current_entry.get())
            reference = float(reference_entry.get())
        except ValueError:
            messagebox.showerror(
                "Invalid Entry", "Enter valid temperature numbers."
            )
            return

        diff = current - reference
        level = effect = advice = ""
        for threshold, level, effect, advice in TEMP_LEVELS:
            if diff <= threshold:
                break

        person = user_data()
        record = {
            "current": current,
            "reference": reference,
            "difference": diff,
        }
        person["eco_actions"]["temperature_records"].append(record)
        save_data()
        render_left_dashboard()

        for w in result_holder.winfo_children():
            w.destroy()

        rows = [
            ("Current Temperature", f"{current:.1f} °C"),
            ("Reference Temperature", f"{reference:.1f} °C"),
            ("Difference", f"{diff:+.1f} °C"),
            ("Impact Level", level),
        ]
        render_table(result_holder, rows)

        effect_label = tk.Label(
            result_holder,
            text=f"Effect: {effect}",
            font=FONTS["body"],
            bg=COLORS["bg"],
            fg=COLORS["text"],
            wraplength=650,
            justify="left",
        )
        effect_label.pack(padx=40, pady=(10, 4), anchor="w")

        advice_label = tk.Label(
            result_holder,
            text=f"Recommended Action: {advice}",
            font=FONTS["body"],
            bg=COLORS["bg"],
            fg=COLORS["accent"],
            wraplength=650,
            justify="left",
        )
        advice_label.pack(padx=40, pady=(0, 14), anchor="w")

    calc_btn = action_button(
        content_frame, "Calculate Impact", calculate, width=25
    )
    calc_btn.pack(pady=10)


# ----------------------------------------------------------------------
# Quiz Workspace
# ----------------------------------------------------------------------
def start_quiz():
    global quiz_index, quiz_score, quiz_order, quiz_answers
    quiz_index = 0
    quiz_score = 0
    quiz_answers = []
    quiz_order = list(range(len(QUIZ)))
    random.shuffle(quiz_order)
    render_quiz_question()


def render_quiz_question():
    global option_buttons
    clear_content()

    if quiz_index >= len(QUIZ):
        render_quiz_results()
        return

    q_idx = quiz_order[quiz_index]
    question, options, correct = QUIZ[q_idx]

    heading(content_frame, f"Question {quiz_index + 1} of {len(QUIZ)}", "h1")
    progress_bar(content_frame, quiz_index + 1, len(QUIZ))
    card(content_frame, question, font=FONTS["h2"])

    option_buttons = []

    def check_answer(opt_idx):
        global quiz_score
        for b in option_buttons:
            b.config(state="disabled", cursor="arrow")

        is_correct = opt_idx == correct
        answer_record = {
            "question": question,
            "selected": options[opt_idx],
            "correct_answer": options[correct],
            "is_correct": is_correct,
        }
        quiz_answers.append(answer_record)

        if is_correct:
            quiz_score += 1
            option_buttons[opt_idx].config(
                bg=COLORS["success"],
                fg=COLORS["white"],
                text=f"✓  {options[opt_idx]}",
            )
        else:
            option_buttons[opt_idx].config(
                bg=COLORS["danger"],
                fg=COLORS["white"],
                text=f"✗  {options[opt_idx]}",
            )
            option_buttons[correct].config(
                bg=COLORS["success"],
                fg=COLORS["white"],
                text=f"✓  {options[correct]}",
            )

        root.after(900, advance_quiz)

    for idx, opt in enumerate(options):
        btn = action_button(
            content_frame, opt, None, primary=False, width=45
        )
        btn.config(command=lambda i=idx: check_answer(i))
        btn.pack(pady=5)
        option_buttons.append(btn)


def advance_quiz():
    global quiz_index
    quiz_index += 1
    render_quiz_question()


def render_quiz_results():
    clear_content()
    person = user_data()

    earned_pts = quiz_score * 2
    person["eco_points"] += earned_pts
    if quiz_score > person["quiz_score"]:
        person["quiz_score"] = quiz_score
    person["quiz_completed"] = True
    save_data()
    render_left_dashboard()

    heading(content_frame, "Quiz Completed! 🎉", "h1")

    summary_text = (
        f"Your Score: {quiz_score} / {len(QUIZ)}\n"
        f"Eco Points Earned: +{earned_pts} pts\n"
        f"High Score: {person['quiz_score']} / {len(QUIZ)}"
    )
    card(content_frame, summary_text, fg=COLORS["accent"], font=FONTS["h2"])

    heading(content_frame, "Review Your Answers", "h2")

    for i, ans in enumerate(quiz_answers, 1):
        is_correct = ans["is_correct"]
        row_bg = COLORS["surface"] if is_correct else "#FCEBEB"
        mark = "✓" if is_correct else "✗"
        mark_color = COLORS["success"] if is_correct else COLORS["danger"]

        row = tk.Frame(
            content_frame,
            bg=row_bg,
            highlightbackground=COLORS["border"],
            highlightthickness=1,
        )
        row.pack(fill="x", padx=40, pady=6)

        question_label = tk.Label(
            row,
            text=f"{mark}  Q{i}. {ans['question']}",
            font=FONTS["body"],
            bg=row_bg,
            fg=mark_color,
            anchor="w",
            wraplength=620,
            justify="left",
        )
        question_label.pack(fill="x", padx=16, pady=(10, 2))

        detail = f"Your answer: {ans['selected']}"
        if not is_correct:
            detail += f"\nCorrect answer: {ans['correct_answer']}"

        detail_label = tk.Label(
            row,
            text=detail,
            font=FONTS["small"],
            bg=row_bg,
            fg=COLORS["muted"],
            anchor="w",
            justify="left",
            wraplength=620,
        )
        detail_label.pack(fill="x", padx=16, pady=(0, 10))

    retake_btn = action_button(
        content_frame, "Retake Quiz 🔄", start_quiz, primary=True, width=25
    )
    retake_btn.pack(pady=10)

    dashboard_btn = action_button(
        content_frame,
        "Return to Dashboard 🏠",
        lambda: show_section("dashboard"),
        primary=False,
        width=25,
    )
    dashboard_btn.pack(pady=5)


# ----------------------------------------------------------------------
# Metrics & Progress Workspace
# ----------------------------------------------------------------------
def render_progress():
    person = user_data()
    heading(content_frame, "Detailed Progress & Metrics", "h1")
    subtext(
        content_frame,
        "An overview of your eco footprint and learning journey.",
    )

    # High-level stats cards summary
    stats_frame = tk.Frame(content_frame, bg=COLORS["bg"])
    stats_frame.pack(pady=10)

    lessons_val = f"{len(person['lessons_completed'])}/{len(LESSONS)}"
    quiz_val = f"{person['quiz_score']}/{len(QUIZ)}"

    stat_cards = [
        ("★ Points", f"{person['eco_points']}", COLORS["primary"]),
        ("📚 Lessons", lessons_val, COLORS["accent"]),
        ("📝 Quiz Best", quiz_val, COLORS["accent"]),
    ]

    for i, (title, val, color) in enumerate(stat_cards):
        box = tk.Frame(
            stats_frame,
            bg=COLORS["surface"],
            width=180,
            height=90,
            highlightbackground=COLORS["border"],
            highlightthickness=1,
        )
        box.pack_propagate(False)
        box.grid(row=0, column=i, padx=10)

        title_label = tk.Label(
            box,
            text=title,
            font=FONTS["small"],
            bg=COLORS["surface"],
            fg=COLORS["muted"],
        )
        title_label.pack(pady=(12, 2))

        value_label = tk.Label(
            box, text=val, font=FONTS["h2"], bg=COLORS["surface"], fg=color
        )
        value_label.pack()

    # Eco Actions Aggregates (as a table)
    heading(content_frame, "Logged Eco Actions", "h2")
    actions = person.get("eco_actions", {})

    p_bottles = actions.get("plastic_bottles", 0)
    idle_hrs = actions.get("idle_hours", 0)
    miles = actions.get("miles_driven", 0)
    f_waste = actions.get("food_waste", 0)
    temp_recs = len(actions.get("temperature_records", []))

    rows = [
        ("Single-Use Bottles Logged", f"{p_bottles:.0f}"),
        ("Idle Electronics Time", f"{idle_hrs:.1f} hours"),
        ("Miles Driven Alone", f"{miles:.1f} miles"),
        ("Food Waste Logged", f"{f_waste:.0f} grams"),
        ("Temperature Impact Assessments", f"{temp_recs} recorded"),
    ]
    render_table(content_frame, rows)

    # Completed Lessons Checklist
    heading(content_frame, "Completed Lessons", "h2")

    if person["lessons_completed"]:
        lines = [f"✓ {title}" for title in person["lessons_completed"]]
        completed_text = "\n".join(lines)
        text_color = COLORS["primary"]
    else:
        completed_text = (
            "No lessons completed yet. Visit Climate Lessons to get started!"
        )
        text_color = COLORS["muted"]

    card(content_frame, completed_text, fg=text_color)


# ----------------------------------------------------------------------
# Application Entry Point
# ----------------------------------------------------------------------
if __name__ == "__main__":
    user_selection()
    root.mainloop()