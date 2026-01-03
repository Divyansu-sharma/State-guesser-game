import turtle
import pandas

screen = turtle.Screen()
screen.setup(width=800,height=700)
screen.title("India state game")
image = "India_states_map.gif"
screen.addshape(image)
turtle.shape(image)

data = pandas.read_csv("28_states.csv")

all_states = data.state.to_list()
guessed_state = []

def draw_box(t, x, y,color, width=100, height=20):
    t.penup()
    t.goto(x - width / 2, y + height / 2)  # Move to top-left corner of the rectangle
    t.pendown()
    t.fillcolor(color)
    t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.right(90)
        t.forward(height)
        t.right(90)
    t.end_fill()
    t.penup()

while len(guessed_state) <28:
    answer_state = screen.textinput(title=f"{len(guessed_state)}/28 Guess the state", prompt="whats another state name?").title()
    print(answer_state)
    if answer_state == "Exit":
        
        for index,row in data.iterrows():
            if row['state'] not in guessed_state:
                t = turtle.Turtle()
                t.hideturtle()
                t.penup()
                x, y = row['x'],row['y']
                draw_box(t, x, y,"yellow")
                t.goto(x, y -7)
                t.write(row['state'], align="center", font=("Arial", 8, "normal"))
        break
    if answer_state in all_states:
        guessed_state.append(answer_state)
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        state_data = data[data.state == answer_state]
        x,y = state_data.x.item(), state_data.y.item()
        draw_box(t, x, y,"white")


        t.goto(x,y - 10)
        # t.goto(int(state_data.x.item()),int(state_data.y.item()))
        t.write(state_data.state.item(), align="center", font=("Arial", 8, "normal"))
    else:
        screen.textinput(title="Invalid Input", prompt="State not recognized or already guessed. Try again. [Click Ok]")

    winner = screen.textinput("Game Over", "You Won! ")
    print(winner)
    screen.exitonclick()

