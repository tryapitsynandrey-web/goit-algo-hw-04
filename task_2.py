"""
Task 2: Koch Snowflake Fractal
Фрактал "сніжинка Коха" з можливістю вказання рівня рекурсії
"""

import turtle
import math
from typing import Tuple


def koch_curve(t: turtle.Turtle, length: float, depth: int) -> None:
    """
    Recursively draw a Koch curve.

    Args:
        t: Turtle object for drawing
        length: Length of the current segment
        depth: Recursion depth (0 means draw a straight line)
    """
    if depth == 0:
        # Base case: draw a straight line
        t.forward(length)
    else:
        # Recursive case: divide into 4 segments with a bump in the middle
        length /= 3
        koch_curve(t, length, depth - 1)  # Segment 1 (60 degrees)
        t.left(60)
        koch_curve(t, length, depth - 1)  # Segment 2
        t.right(120)
        koch_curve(t, length, depth - 1)  # Segment 3
        t.left(60)
        koch_curve(t, length, depth - 1)  # Segment 4


def koch_snowflake(t: turtle.Turtle, length: float, depth: int) -> None:
    """
    Draw a complete Koch snowflake (three Koch curves forming a triangle).

    Args:
        t: Turtle object for drawing
        length: Length of each side of the snowflake
        depth: Recursion depth for each curve
    """
    for _ in range(3):
        koch_curve(t, length, depth)
        t.right(120)  # Turn 120 degrees for the next side


def setup_screen(width: int = 800, height: int = 800) -> Tuple[turtle.Screen, turtle.Turtle]:
    """
    Set up the turtle graphics screen and return screen and turtle objects.

    Args:
        width: Width of the screen
        height: Height of the screen

    Returns:
        Tuple of (screen, turtle) objects
    """
    screen = turtle.Screen()
    screen.setup(width, height)
    screen.bgcolor("white")

    t = turtle.Turtle()
    t.speed(0)  # Maximum speed
    t.pensize(2)
    t.pencolor("blue")

    # Position the turtle to center the snowflake
    t.penup()
    t.goto(-length / 2, length / 3)
    t.pendown()

    return screen, t


def main():
    """
    Main function to run the Koch snowflake visualization.
    User can specify the recursion depth.
    """
    print("Koch Snowflake Fractal Visualization")
    print("=" * 50)

    # Get recursion depth from user
    while True:
        try:
            depth = int(input("Enter the recursion depth (0-7, recommended 0-5): "))
            if depth < 0:
                print("Depth must be non-negative. Try again.")
                continue
            if depth > 8:
                print("Warning: High depth values may take a long time to draw.")
                confirm = input("Continue? (y/n): ")
                if confirm.lower() != 'y':
                    continue
            break
        except ValueError:
            print("Please enter a valid integer.")

    # Calculate length based on depth
    # Larger snowflakes for smaller depths, smaller for larger depths
    length = 400 if depth <= 2 else 300 if depth <= 4 else 200

    print(f"\nRecursion depth: {depth}")
    print(f"Initial segment length: {length}")
    print("\nDrawing Koch snowflake...")
    print("(Close the window to exit)")

    screen, t = setup_screen()

    try:
        koch_snowflake(t, length, depth)
        t.hideturtle()
        print("Drawing completed!")
        screen.exitonclick()
    except Exception as e:
        print(f"Error during drawing: {e}")
        t.hideturtle()
        screen.exitonclick()


if __name__ == "__main__":
    main()
