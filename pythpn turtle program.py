import tkinter as tk
import turtle

def generate_lsystem(axiom, rules, iterations):
    current = axiom
    for _ in range(iterations):
        next_string = ""
        for ch in current:
            if ch in rules:
                next_string += rules[ch]
            else:
                next_string += ch
        current = next_string
    return current

def draw_lsystem(commands, angle):
    t.clear()
    t.penup()
    t.goto(0, -200)
    t.setheading(90)
    t.pendown()

    for ch in commands:
        if ch == "F":
            t.forward(5)
        elif ch == "+":
            t.right(angle)
        elif ch == "-":
            t.left(angle)

def generate():
    axiom = axiom_entry.get()
    rules_input = rules_entry.get("1.0", tk.END).strip()
    angle = float(angle_entry.get())
    iterations = int(iter_entry.get())

    rules = {}
    for line in rules_input.splitlines():
        key, value = line.split("=")
        rules[key.strip()] = value.strip()

    result = generate_lsystem(axiom, rules, iterations)
    draw_lsystem(result, angle)

# ---------------- GUI ----------------

root = tk.Tk()
root.title("L-System Fractal Architect")

canvas = tk.Canvas(root, width=1000, height=1000)
canvas.pack(side=tk.LEFT)

screen = turtle.TurtleScreen(canvas)
t = turtle.RawTurtle(screen)
t.speed(0)

control = tk.Frame(root)
control.pack(side=tk.RIGHT, padx=10)

tk.Label(control, text="Axiom").pack()
axiom_entry = tk.Entry(control)
axiom_entry.pack()

tk.Label(control, text="Rules (e.g. F=F+F)").pack()
rules_entry = tk.Text(control, height=5, width=20)
rules_entry.pack()

tk.Label(control, text="Angle").pack()
angle_entry = tk.Entry(control)
angle_entry.pack()

tk.Label(control, text="Iterations").pack()
iter_entry = tk.Entry(control)
iter_entry.pack()

tk.Button(control, text="Generate", command=generate).pack(pady=10)

root.mainloop()
