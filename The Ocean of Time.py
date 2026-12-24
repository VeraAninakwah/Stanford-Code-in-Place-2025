from graphics import Canvas
import time

CANVAS_WIDTH = 600
CANVAS_HEIGHT = 500

USE_TEST_TIMER = False

if USE_TEST_TIMER:
    TIMER_SECONDS = 10
else:
    TIMER_SECONDS = 25 * 60

MESSAGE_DURATION = 4


def main():
    canvas = Canvas(CANVAS_WIDTH, CANVAS_HEIGHT)

    draw_background(canvas)
    draw_title(canvas)
    draw_ocean(canvas)
    draw_leaves(canvas)

    # Both buttons remain visible.
    draw_start_button(canvas)
    draw_again_button(canvas)

    while True:
        droplet = draw_droplet(canvas)

        timer = canvas.create_text(
            300, 275,
            text="25:00",
            font="Arial 28 bold",
            color="#073B59",
            anchor="center"
        )

        wait_for_start(canvas)
        countdown(canvas, timer)

        animate_droplet(canvas, droplet)

        # Remove the droplet after its fall.
        for part in droplet:
            canvas.delete(part)

        # Show the water ripples and reflection question.
        ripple_parts = create_ripples(canvas)
        question_parts = show_reflection_question(canvas)

        time.sleep(MESSAGE_DURATION)

        # Remove only the temporary ripples and question.
        for part in ripple_parts:
            canvas.delete(part)

        for part in question_parts:
            canvas.delete(part)

        # Wait for the next session.
        wait_for_again(canvas)


def draw_background(canvas):
    canvas.create_rectangle(
        0, 0, 600, 500, "#FFD166"
    )

    canvas.create_oval(
        420, 105, 550, 235, "#F5A742"
    )

    canvas.create_oval(
        450, 125, 520, 195, "#FFE9A6"
    )


def draw_title(canvas):
    # Clean, bold and prominent heading.
    canvas.create_text(
        300, 38,
        text="MY OCEAN OF TIME",
        font="Arial 30 bold",
        color="#073B59",
        anchor="center"
    )

    # Decorative underline
    canvas.create_line(
        185, 62, 415, 62, "#F08A24"
    )

    # Bold italic tagline
    canvas.create_text(
        300, 88,
        text="Make This Droplet Count. Make Every Minute Count.",
        font="Arial 13 bold italic",
        color="#754313",
        anchor="center"
    )


def draw_ocean(canvas):
    canvas.create_rectangle(
        0, 320, 600, 500, "#075985"
    )

    canvas.create_oval(
        0, 295, 600, 345, "#1597B8"
    )

    for x in range(20, 580, 90):
        canvas.create_line(
            x, 365, x + 45, 365, "#70D5E8"
        )

        canvas.create_line(
            x + 20, 410, x + 65, 410, "#42B6D0"
        )

    for x in range(40, 580, 100):
        canvas.create_oval(
            x, 445, x + 6, 451, "#C6F8FF"
        )


def draw_leaves(canvas):
    draw_leaf_cluster(canvas, 15, 300, "#387D45")
    draw_leaf_cluster(canvas, 65, 325, "#6D9D45")
    draw_leaf_cluster(canvas, 10, 390, "#A1B85A")

    draw_leaf_cluster(canvas, 520, 300, "#387D45")
    draw_leaf_cluster(canvas, 555, 345, "#6D9D45")
    draw_leaf_cluster(canvas, 495, 390, "#A1B85A")


def draw_leaf_cluster(canvas, x, y, color):
    canvas.create_line(
        x, y + 30, x + 35, y - 10, "#526B36"
    )

    canvas.create_oval(
        x - 5, y + 5, x + 18, y + 25, color
    )

    canvas.create_oval(
        x + 12, y - 5, x + 35, y + 15, color
    )

    canvas.create_oval(
        x + 22, y + 15, x + 45, y + 35, color
    )


def draw_start_button(canvas):
    canvas.create_rectangle(
        15, 15, 185, 60, "#075985"
    )

    canvas.create_line(
        22, 19, 178, 19, "#80E5F5"
    )

    canvas.create_text(
        100, 38,
        text="START 25 MIN",
        font="Arial 14 bold",
        color="white",
        anchor="center"
    )


def draw_again_button(canvas):
    canvas.create_rectangle(
        170, 435, 430, 480, "#F7A928"
    )

    canvas.create_line(
        180, 438, 420, 438, "#FFE5A0"
    )

    canvas.create_text(
        300, 458,
        text="RUN ANOTHER 25 MINUTES",
        font="Arial 14 bold",
        color="#54300B",
        anchor="center"
    )


def draw_droplet(canvas):
    body = canvas.create_oval(
        268, 155, 332, 245, "#078FC2"
    )

    upper = canvas.create_oval(
        280, 125, 320, 195, "#078FC2"
    )

    inner = canvas.create_oval(
        278, 165, 322, 235, "#12A9D5"
    )

    shade = canvas.create_oval(
        283, 210, 325, 241, "#056A9D"
    )

    shine = canvas.create_oval(
        278, 166, 291, 205, "#D5FAFF"
    )

    sparkle = canvas.create_oval(
        295, 145, 304, 155, "white"
    )

    label = canvas.create_text(
        300, 205,
        text="25 MIN",
        font="Arial 12 bold",
        color="white",
        anchor="center"
    )

    return [
        body, upper, inner, shade,
        shine, sparkle, label
    ]


def wait_for_start(canvas):
    while True:
        canvas.wait_for_click()

        mouse_x = canvas.get_mouse_x()
        mouse_y = canvas.get_mouse_y()

        if 15 <= mouse_x <= 185 and 15 <= mouse_y <= 60:
            break


def wait_for_again(canvas):
    while True:
        canvas.wait_for_click()

        mouse_x = canvas.get_mouse_x()
        mouse_y = canvas.get_mouse_y()

        if 170 <= mouse_x <= 430 and 435 <= mouse_y <= 480:
            break


def countdown(canvas, timer):
    start_time = time.time()

    while True:
        elapsed = time.time() - start_time

        remaining = max(
            0, TIMER_SECONDS - int(elapsed)
        )

        minutes = remaining // 60
        seconds = remaining % 60

        display = "{:02d}:{:02d}".format(
            minutes, seconds
        )

        canvas.delete(timer)

        timer = canvas.create_text(
            300, 275,
            text=display,
            font="Arial 28 bold",
            color="#073B59",
            anchor="center"
        )

        if remaining == 0:
            break

        time.sleep(0.2)


def animate_droplet(canvas, droplet):
    for step in range(45):
        for part in droplet:
            canvas.move(part, 0, 3)

        time.sleep(0.025)


def create_ripples(canvas):
    ripple_parts = []

    for size in range(25, 155, 25):
        outer = canvas.create_oval(
            300 - size,
            320 - size // 5,
            300 + size,
            320 + size // 5,
            "#83DCEB"
        )

        inner = canvas.create_oval(
            300 - size // 2,
            320 - size // 10,
            300 + size // 2,
            320 + size // 10,
            "#B5F3F5"
        )

        ripple_parts.append(outer)
        ripple_parts.append(inner)

        time.sleep(0.08)

    return ripple_parts


def show_reflection_question(canvas):
    question = canvas.create_text(
        300, 365,
        text="DID YOU MEET YOUR GOAL?",
        font="Arial 19 bold",
        color="white",
        anchor="center"
    )

    message = canvas.create_text(
        300, 395,
        text="Every moment is part of your story.",
        font="Arial 13 bold italic",
        color="#C6F8FF",
        anchor="center"
    )

    return [question, message]


if __name__ == '__main__':
    main()
