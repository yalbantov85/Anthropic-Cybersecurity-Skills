"""Eight short Python lessons for the learning UI.

The API returns these fields to the browser. Solution code stays in the tests.
"""

LESSONS = [
    {
        "id": "print",
        "title": "Print a line",
        "explanation": (
            "print() writes a line of text. Quotes mark a string. "
            "Without quotes, Python treats the word as a name."
        ),
        "example": 'print("Hello")\n',
        "starter": 'print("Hello")\n',
        "task": "Change the text so the program prints Hello, Python.",
        "expected": "Hello, Python",
    },
    {
        "id": "names",
        "title": "Give a value a name",
        "explanation": (
            "A variable is a label for a value. The name goes on the left of =, "
            "and the value goes on the right. Later lines can use that name."
        ),
        "example": 'name = "Ada"\nprint(name)\n',
        "starter": 'name = "Ada"\n# Print the name on its own line.\n',
        "task": "Print the value stored in name.",
        "expected": "Ada",
    },
    {
        "id": "numbers",
        "title": "Do arithmetic",
        "explanation": (
            "Python calculates with +, -, *, and /. print() shows the result, "
            "not the expression you typed."
        ),
        "example": "print(20 + 22)\n",
        "starter": "print(40 - 2)\n",
        "task": "Print the result of 40 plus 2.",
        "expected": "42",
    },
    {
        "id": "strings",
        "title": "Join text",
        "explanation": (
            "Text in quotes can be joined with +. A space is a string too, "
            'written as " ".'
        ),
        "example": 'print("Hello" + " " + "world")\n',
        "starter": 'greeting = "Hello" + "world"\nprint(greeting)\n',
        "task": "Join the words so the program prints Hello world, with a space.",
        "expected": "Hello world",
    },
    {
        "id": "lists",
        "title": "Pick from a list",
        "explanation": (
            "A list holds values in order, inside square brackets. "
            "The first item is index 0. The last item is index -1."
        ),
        "example": 'colors = ["red", "green", "blue"]\nprint(colors[-1])\n',
        "starter": "numbers = [1, 2, 3]\nprint(numbers[0])\n",
        "task": "Print the last number in the list.",
        "expected": "3",
    },
    {
        "id": "decisions",
        "title": "Choose with if",
        "explanation": (
            "if runs the indented lines only when the test is true. "
            "The colon starts that block."
        ),
        "example": 'n = 5\nif n > 0:\n    print("positive")\n',
        "starter": 'n = 5\nif n > 0:\n    print("negative")\n',
        "task": "When n is greater than 0, print positive.",
        "expected": "positive",
    },
    {
        "id": "loops",
        "title": "Repeat with for",
        "explanation": (
            "for n in range(1, 4) sets n to 1, then 2, then 3. "
            "range stops before the end number. Each pass runs the indented lines."
        ),
        "example": "for n in range(1, 4):\n    print(n)\n",
        "starter": "for n in range(3):\n    print(n)\n",
        "task": "Print 1, 2, and 3, each on its own line.",
        "expected": "1\n2\n3",
    },
    {
        "id": "functions",
        "title": "Define a function",
        "explanation": (
            "def names a recipe. return hands a value back to the caller. "
            "Nothing appears until you call the function and print the result."
        ),
        "example": 'def greet(name):\n    return "Hello, " + name\n\nprint(greet("Ada"))\n',
        "starter": "def double(n):\n    return n\n\nprint(double(21))\n",
        "task": "Make double return twice its input, then print double(21).",
        "expected": "42",
    },
]


def public_lessons():
    """Lesson payload safe to send to the browser."""
    return [
        {
            "id": lesson["id"],
            "title": lesson["title"],
            "explanation": lesson["explanation"],
            "example": lesson["example"],
            "starter": lesson["starter"],
            "task": lesson["task"],
            "expected": lesson["expected"],
        }
        for lesson in LESSONS
    ]


def lesson_by_id(lesson_id):
    for lesson in LESSONS:
        if lesson["id"] == lesson_id:
            return lesson
    return None
