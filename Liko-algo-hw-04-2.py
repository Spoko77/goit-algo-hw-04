"""
Завдання 2
Напишіть програму на Python, яка використовує рекурсію для створення
фракталу «сніжинка Коха» за умови, що користувач повинен мати можливість
вказати рівень рекурсії.
"""

import turtle


def koch_curve(t, length, level):
    if level == 0:
        t.forward(length)
    else:
        length /= 3
        koch_curve(t, length, level - 1)
        t.left(60)
        koch_curve(t, length, level - 1)
        t.right(120)
        koch_curve(t, length, level - 1)
        t.left(60)
        koch_curve(t, length, level - 1)


def draw_snowflake(level, size=300):
    screen = turtle.Screen()
    screen.title(f"Сніжинка Коха, рівень {level}")
    screen.bgcolor("white")

    t = turtle.Turtle()
    t.speed(0)
    t.color("blue")

    t.penup()
    t.goto(-size / 2, size / 3)
    t.pendown()

    for _ in range(3):
        koch_curve(t, size, level)
        t.right(120)

    t.hideturtle()
    screen.mainloop()


def main():
    try:
        level = int(input("Введіть рівень рекурсії (наприклад, 3): "))
        if level < 0:
            print("Рівень не може бути від'ємним")
            return
    except ValueError:
        print("Потрібно ввести ціле число")
        return

    draw_snowflake(level)


if __name__ == "__main__":
    main()
