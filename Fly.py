import tkinter as tk
import random

# ---------------------------
# Main Window
# ---------------------------
root = tk.Tk()
root.title("Animated Calculator")
root.geometry("500x700")
root.configure(bg="#1e1e1e")

# ---------------------------
# Display
# ---------------------------
display = tk.Entry(
    root,
    font=("Arial", 28),
    justify="right",
    bg="#2d2d2d",
    fg="white",
    bd=0
)
display.pack(fill="x", padx=20, pady=20, ipady=20)

# ---------------------------
# Animation: Flying Character
# ---------------------------
def animate_fly(char, start_x, start_y):

    fly = tk.Label(
        root,
        text=char,
        font=("Arial", 20, "bold"),
        fg="#00ff99",
        bg="#1e1e1e"
    )

    fly.place(x=start_x, y=start_y)

    target_x = 250
    target_y = 60

    dx = (target_x - start_x) / 20
    dy = (target_y - start_y) / 20

    def move(step=0):
        if step < 20:
            fly.place(
                x=start_x + dx * step,
                y=start_y + dy * step
            )
            root.after(15, lambda: move(step + 1))
        else:
            fly.destroy()

    move()


# ---------------------------
# Confetti Burst
# ---------------------------
def confetti():

    colors = [
        "#ff1744",
        "#00e676",
        "#2979ff",
        "#ffea00",
        "#ff9100",
        "#d500f9"
    ]

    particles = []

    for _ in range(50):

        particle = tk.Label(
            root,
            text="●",
            fg=random.choice(colors),
            bg="#1e1e1e",
            font=("Arial", 10)
        )

        particle.place(x=250, y=80)

        dx = random.randint(-12, 12)
        dy = random.randint(-12, 12)

        particles.append((particle, dx, dy))

    def explode(step=0):

        if step < 25:

            for p, dx, dy in particles:

                x = p.winfo_x()
                y = p.winfo_y()

                p.place(
                    x=x + dx,
                    y=y + dy
                )

            root.after(25, lambda: explode(step + 1))

        else:
            for p, _, _ in particles:
                p.destroy()

    explode()


# ---------------------------
# Calculator Logic
# ---------------------------
def button_click(value, button):

    current = display.get()

    if value == "=":

        try:
            result = str(eval(current))

            display.delete(0, tk.END)
            display.insert(0, result)

            confetti()

        except:
            display.delete(0, tk.END)
            display.insert(0, "Error")

    elif value == "C":

        display.delete(0, tk.END)

    else:

        display.insert(tk.END, value)

        x = button.winfo_rootx() - root.winfo_rootx()
        y = button.winfo_rooty() - root.winfo_rooty()

        animate_fly(value, x + 30, y)


# ---------------------------
# Buttons
# ---------------------------
frame = tk.Frame(root, bg="#1e1e1e")
frame.pack(expand=True, fill="both", padx=10, pady=10)

buttons = [
    ["C", "/", "*", "-"],
    ["7", "8", "9", "+"],
    ["4", "5", "6", "("],
    ["1", "2", "3", ")"],
    ["0", ".", "%", "="]
]

for r in range(5):
    frame.rowconfigure(r, weight=1)

for c in range(4):
    frame.columnconfigure(c, weight=1)

for r, row in enumerate(buttons):

    for c, text in enumerate(row):

        if text == "=":
            color = "#00c853"
        elif text in ["+", "-", "*", "/", "%"]:
            color = "#ff9100"
        elif text == "C":
            color = "#d50000"
        else:
            color = "#424242"

        btn = tk.Button(
            frame,
            text=text,
            font=("Arial", 20, "bold"),
            bg=color,
            fg="white",
            bd=0,
            activebackground="#666666"
        )

        btn.grid(
            row=r,
            column=c,
            sticky="nsew",
            padx=6,
            pady=6
        )

        btn.config(
            command=lambda t=text, b=btn:
            button_click(t, b)
        )

# ---------------------------
# Start
# ---------------------------
root.mainloop()