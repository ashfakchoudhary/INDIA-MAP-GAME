import turtle
import pandas

screen = turtle.Screen()
screen.title("INDIA State Game")
image = "India-states.gif"
screen.addshape(image)

turtle.shape(image)

data = pandas.read_csv("states.csv")
all_states = data.state.to_list()
guessed_state = []


while len(guessed_state) < 37:
    answer_state = screen.textinput(title=f"{len(guessed_state)}/37 State Correct",
                                     prompt="What's another states's name?").title()

    # if answer_state is one of the states in all the states of the states.csv
    if answer_state == "Exit":
        break
    if answer_state in all_states:
        guessed_state.append(answer_state)
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        state_data = data[data.state == answer_state]
        t.goto(state_data.x.item(), state_data.y.item())
        t.write(state_data.state.item())






