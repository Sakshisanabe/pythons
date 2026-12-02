import random
import time
import turtle

DELAY = 0.1
SEGMENT_SIZE = 20
BOUNDARY = 280


def create_segment(color):
    seg = turtle.Turtle()
    seg.speed(0)
    seg.shape("square")
    seg.color(color)
    seg.penup()
    return seg


def spawn_food(food, head, segments):
    while True:
        x = random.randrange(-BOUNDARY, BOUNDARY + 1, SEGMENT_SIZE)
        y = random.randrange(-BOUNDARY, BOUNDARY + 1, SEGMENT_SIZE)
        positions = [(head.xcor(), head.ycor())] + [
            (s.xcor(), s.ycor()) for s in segments
        ]
        if (x, y) not in positions:
            food.goto(x, y)
            break


def main():
    screen = turtle.Screen()
    screen.title("Snake Game")
    screen.bgcolor("black")
    screen.setup(width=620, height=620)
    screen.tracer(0)

    head = create_segment("lime")
    head.goto(0, 0)
    head.direction = "stop"

    food = create_segment("red")
    food.shape("circle")
    spawn_food(food, head, [])

    score = 0
    high_score = 0
    segments = []

    pen = turtle.Turtle()
    pen.speed(0)
    pen.color("white")
    pen.penup()
    pen.hideturtle()
    pen.goto(0, 275)

    def update_score():
        pen.clear()
        pen.write(
            f"Score: {score}  High Score: {high_score}",
            align="center",
            font=("Courier", 18, "bold"),
        )

    def set_direction(new_dir):
        opposites = {
            "up": "down",
            "down": "up",
            "left": "right",
            "right": "left",
        }
        if head.direction != opposites.get(new_dir):
            head.direction = new_dir

    def move():
        x, y = head.xcor(), head.ycor()
        if head.direction == "up":
            head.sety(y + SEGMENT_SIZE)
        elif head.direction == "down":
            head.sety(y - SEGMENT_SIZE)
        elif head.direction == "left":
            head.setx(x - SEGMENT_SIZE)
        elif head.direction == "right":
            head.setx(x + SEGMENT_SIZE)

    def reset_game():
        nonlocal score, segments
        time.sleep(0.5)
        head.goto(0, 0)
        head.direction = "stop"
        for seg in segments:
            seg.hideturtle()
        segments.clear()
        score = 0
        update_score()
        spawn_food(food, head, segments)

    screen.listen()
    screen.onkeypress(lambda: set_direction("up"), "Up")
    screen.onkeypress(lambda: set_direction("down"), "Down")
    screen.onkeypress(lambda: set_direction("left"), "Left")
    screen.onkeypress(lambda: set_direction("right"), "Right")
    screen.onkeypress(lambda: set_direction("up"), "w")
    screen.onkeypress(lambda: set_direction("down"), "s")
    screen.onkeypress(lambda: set_direction("left"), "a")
    screen.onkeypress(lambda: set_direction("right"), "d")

    update_score()

    while True:
        screen.update()

        if head.direction != "stop":
            for i in range(len(segments) - 1, 0, -1):
                segments[i].goto(segments[i - 1].xcor(), segments[i - 1].ycor())
            if segments:
                segments[0].goto(head.xcor(), head.ycor())

            move()

            if (
                abs(head.xcor()) > BOUNDARY
                or abs(head.ycor()) > BOUNDARY
            ):
                reset_game()
            else:
                for seg in segments:
                    if head.distance(seg) < SEGMENT_SIZE * 0.5:
                        reset_game()
                        break

        if head.distance(food) < SEGMENT_SIZE * 0.5:
            spawn_food(food, head, segments)
            new_seg = create_segment("green")
            segments.append(new_seg)
            score += 10
            if score > high_score:
                high_score = score
            update_score()

        time.sleep(DELAY)


if __name__ == "__main__":
    main()