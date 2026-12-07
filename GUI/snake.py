
import tkinter as tk
import random

# Game settings
WIDTH = 600
HEIGHT = 400
CELL_SIZE = 20
SPEED = 120

# Game variables
snake = []
food = None
direction = "Right"
score = 0
game_over = False
after_id = None


# Main window
root = tk.Tk()
root.title("Snake Game")
root.geometry("600x480")
root.resizable(False, False)
root.configure(bg="#222222")


# Score label
score_label = tk.Label(
    root,
    text="Score: 0",
    font=("Arial", 18, "bold"),
    bg="#222222",
    fg="white"
)
score_label.pack(pady=10)


# Game canvas
canvas = tk.Canvas(
    root,
    width=WIDTH,
    height=HEIGHT,
    bg="black",
    highlightthickness=0
)
canvas.pack()


def create_snake():
    global snake

    snake = [
        (100, 100),
        (80, 100),
        (60, 100)
    ]


def create_food():
    global food

    while True:
        x = random.randrange(0, WIDTH, CELL_SIZE)
        y = random.randrange(0, HEIGHT, CELL_SIZE)

        if (x, y) not in snake:
            food = (x, y)
            break


def draw_game():
    canvas.delete("all")

    # Draw food
    x, y = food

    canvas.create_oval(
        x, y,
        x + CELL_SIZE,
        y + CELL_SIZE,
        fill="red",
        outline=""
    )

    # Draw snake
    for index, (x, y) in enumerate(snake):

        color = "#00FF00" if index == 0 else "#008000"

        canvas.create_rectangle(
            x, y,
            x + CELL_SIZE,
            y + CELL_SIZE,
            fill=color,
            outline="black"
        )


def change_direction(new_direction):

    global direction

    # Prevent opposite direction
    opposites = {
        "Up": "Down",
        "Down": "Up",
        "Left": "Right",
        "Right": "Left"
    }

    if new_direction != opposites[direction]:
        direction = new_direction


def move_snake():

    global snake, score, game_over, food, after_id

    if game_over:
        return

    # Get current head position
    x, y = snake[0]

    # Calculate next position
    if direction == "Up":
        y -= CELL_SIZE

    elif direction == "Down":
        y += CELL_SIZE

    elif direction == "Left":
        x -= CELL_SIZE

    elif direction == "Right":
        x += CELL_SIZE

    new_head = (x, y)

    # Check wall collision
    if (
        x < 0 or x >= WIDTH or
        y < 0 or y >= HEIGHT
    ):
        end_game()
        return

    # Check food collision
    eating = new_head == food

    # Check self collision
    body = snake if eating else snake[:-1]

    if new_head in body:
        end_game()
        return

    # Move snake
    snake.insert(0, new_head)

    if eating:
        score += 10
        score_label.config(text=f"Score: {score}")
        create_food()
    else:
        snake.pop()

    draw_game()

    after_id = root.after(SPEED, move_snake)


def end_game():

    global game_over

    game_over = True

    canvas.create_text(
        WIDTH // 2,
        HEIGHT // 2 - 20,
        text="GAME OVER!",
        fill="red",
        font=("Arial", 30, "bold")
    )

    canvas.create_text(
        WIDTH // 2,
        HEIGHT // 2 + 20,
        text=f"Final Score: {score}",
        fill="white",
        font=("Arial", 18)
    )


def restart_game():

    global score, direction, game_over, after_id

    if after_id is not None:
        root.after_cancel(after_id)
        after_id = None

    score = 0
    direction = "Right"
    game_over = False

    score_label.config(text="Score: 0")

    create_snake()
    create_food()
    draw_game()

    move_snake()


# Keyboard controls
root.bind("<Up>", lambda event: change_direction("Up"))
root.bind("<Down>", lambda event: change_direction("Down"))
root.bind("<Left>", lambda event: change_direction("Left"))
root.bind("<Right>", lambda event: change_direction("Right"))

# WASD controls
root.bind("w", lambda event: change_direction("Up"))
root.bind("s", lambda event: change_direction("Down"))
root.bind("a", lambda event: change_direction("Left"))
root.bind("d", lambda event: change_direction("Right"))


# Restart button
restart_button = tk.Button(
    root,
    text="Restart Game",
    font=("Arial", 12, "bold"),
    bg="#00AA55",
    fg="white",
    command=restart_game
)
restart_button.pack(pady=10)


# Start game
create_snake()
create_food()
draw_game()
move_snake()

root.mainloop()
