# =====================================================
# GUI
# =====================================================

title = tk.Label(
    root,
    text="Professional Password Generator",
    font=("Arial", 20, "bold")
)
title.pack(pady=10)

# Password Entry
entry = tk.Entry(
    root,
    textvariable=password_var,
    font=("Consolas", 16),
    width=40,
    justify="center"
)
entry.pack(pady=10)

# Length
length_label = tk.Label(
    root,
    text="Password Length"
)
length_label.pack()

length_slider = tk.Scale(
    root,
    from_=4,
    to=64,
    orient="horizontal",
    variable=length_var,
    length=300
)
length_slider.pack()

# Checkboxes
frame = tk.Frame(root)
frame.pack(pady=15)

tk.Checkbutton(
    frame,
    text="Uppercase",
    variable=uppercase_var
).grid(row=0, column=0, sticky="w", padx=10)

tk.Checkbutton(
    frame,
    text="Lowercase",
    variable=lowercase_var
).grid(row=0, column=1, sticky="w", padx=10)

tk.Checkbutton(
    frame,
    text="Numbers",
    variable=numbers_var
).grid(row=1, column=0, sticky="w", padx=10)

tk.Checkbutton(
    frame,
    text="Symbols",
    variable=symbols_var
).grid(row=1, column=1, sticky="w", padx=10)

tk.Checkbutton(
    frame,
    text="Exclude Similar Characters",
    variable=similar_var
).grid(row=2, column=0, sticky="w", padx=10)

tk.Checkbutton(
    frame,
    text="Exclude Ambiguous Characters",
    variable=ambiguous_var
).grid(row=2, column=1, sticky="w", padx=10)

# Strength Label
strength = tk.Label(
    root,
    textvariable=strength_var,
    font=("Arial", 12, "bold")
)
strength.pack(pady=10)

# Buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=15)

generate_btn = tk.Button(
    button_frame,
    text="Generate Password",
    width=18,
    command=generate
)
generate_btn.grid(row=0, column=0, padx=5)

copy_btn = tk.Button(
    button_frame,
    text="Copy",
    width=10,
    command=copy_password
)
copy_btn.grid(row=0, column=1, padx=5)

save_btn = tk.Button(
    button_frame,
    text="Save",
    width=10,
    command=save
)
save_btn.grid(row=0, column=2, padx=5)

many_btn = tk.Button(
    button_frame,
    text="Generate 10",
    width=12,
    command=generate_many
)
many_btn.grid(row=0, column=3, padx=5)