import turtle
import time

# Set Up The Screen
screen = turtle.Screen()
screen.setup(600, 800)
screen.bgcolor("#5B2C34") # Burgundy background from the image
screen.title("HAPPY BIRTHDAY LETTER FOR MY LOVED ONE")

# Create Turtle
box_turtle = turtle.Turtle()
box_turtle.hideturtle()
box_turtle.speed(0)
box_turtle.color("#D8C6C9") # Light border color
box_turtle.pensize(3)

text_turtle = turtle.Turtle()
text_turtle.hideturtle()
text_turtle.speed(0)
text_turtle.color("#EAE0E2") # Light text color
text_turtle.penup()

deco_turtle = turtle.Turtle()
deco_turtle.hideturtle()
deco_turtle.speed(0)

# Function To Draw The Rounded Box Slowly
def draw_box(t):
    t.penup()
    t.goto(-200, 250)
    t.pendown()
    t.fillcolor("#7A3B44") # Inner box color
    t.begin_fill()
    for _ in range(2):
        t.forward(400)
        t.circle(-30, 90)
        t.forward(400)
        t.circle(-30, 90)
    t.end_fill()

# Function To Write Text Smoothly
def write_smoothly(t, message, position, font_size, delay=(0.05)):
    t.goto(position)
    lines = message.split('\n')
    for line in lines:
        t.write(line, align="center", font=("Georgia", font_size, "normal"))
        t.sety(t.ycor() - (font_size + 15)) # Move down for next line
        time.sleep(delay * len(line.split())) # Pause based on word count for smoothness

# Main Animation  Sequence
def animate():
    # draw the main box and decorations slowly
    draw_box(box_turtle)

    # Top Decorations (Simplified placeholder)
    deco_turtle.penup()
    deco_turtle.goto(-150, 320)
    deco_turtle.color("#D8C6C9")
    deco_turtle.write("Happy", font=("Brush Script MT", 50, "italic"))
    deco_turtle.goto(-180, 260)
    deco_turtle.write("Birthday", font=("Brush Script MT", 50, "italic"))

    # Bottom Decorations (Simplified Placeholder)
    deco_turtle.goto(-220, -300)
    deco_turtle.write("🍓🎂", font=("Arial", 60, "normal"))

    # Write The Main Message Smoothly Inside The Box
    message = """
Happy Birthday!🎉
I hope today brings you a smile and
reminds you that you matter. May this new year
of your life be filled with good moments,
calm days, and little reasons to be happy.
Wishing you health, peace, and many things
to look forward to.

Have a lovely birthday and a great year ahead.🎀
"""
    write_smoothly(text_turtle, message, (0, 180), 16, delay=0.08)

# Run the animation
animate()

# Keep window open
turtle.done()
