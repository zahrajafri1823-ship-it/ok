import turtle

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("white")

# Create a turtle object
flower = turtle.Turtle()
flower.speed(10)  # Set the drawing speed (1 is slowest, 10 is fastest)

# Define a function to draw a single petal
def draw_petal():
    flower.circle(100, 60) # Draw the first half of the petal
    flower.left(120)       # Turn left to complete the petal shape
    flower.circle(100, 60) # Draw the second half
    flower.left(120)

# Draw all petals
flower.pencolor("purple")
for _ in range(6):
    flower.begin_fill()
    flower.color("purple") # Fill the petal with color
    draw_petal()
    flower.end_fill()
    flower.left(60) # Rotate to start the next petal

# Draw the flower center
flower.penup()
flower.goto(0, -40) # Move to the center of the flower
flower.pendown()
flower.begin_fill()
flower.color("yellow")
flower.circle(40) # Draw the yellow center
flower.end_fill()

# Hide the turtle and keep the window open
flower.hideturtle()
turtle.done()
