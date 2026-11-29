"""Short Python lessons for the learning UI.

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
    {
        "id": "else",
        "title": "Handle the other case",
        "explanation": (
            "else runs when the if test is false. It sits at the same indent as if, "
            "with its own colon and indented lines."
        ),
        "example": 'n = 0\nif n > 0:\n    print("positive")\nelse:\n    print("not positive")\n',
        "starter": 'n = 0\nif n > 0:\n    print("positive")\nelse:\n    print("zero")\n',
        "task": "In the else branch, print not positive.",
        "expected": "not positive",
    },
    {
        "id": "elif",
        "title": "Add another test",
        "explanation": (
            "elif is a second if, checked only when the first test is false. "
            "Python keeps the first branch that is true."
        ),
        "example": 'score = 85\nif score >= 90:\n    print("A")\nelif score >= 80:\n    print("B")\nelse:\n    print("C")\n',
        "starter": 'score = 85\nif score >= 90:\n    print("A")\nelif score >= 90:\n    print("B")\nelse:\n    print("C")\n',
        "task": "Make a score of 85 print B.",
        "expected": "B",
    },
    {
        "id": "while",
        "title": "Repeat with while",
        "explanation": (
            "while repeats as long as its test stays true. Something inside the "
            "block has to change, or the loop never stops."
        ),
        "example": "n = 1\nwhile n <= 3:\n    print(n)\n    n = n + 1\n",
        "starter": "n = 1\nwhile n < 3:\n    print(n)\n    n = n + 1\n",
        "task": "Print 1, 2, and 3, each on its own line.",
        "expected": "1\n2\n3",
    },
    {
        "id": "dictionaries",
        "title": "Look up a dictionary",
        "explanation": (
            "A dictionary pairs keys with values, inside curly braces. "
            'person["city"] reads the value stored under the key "city".'
        ),
        "example": 'person = {"name": "Ada", "city": "London"}\nprint(person["city"])\n',
        "starter": 'person = {"name": "Ada", "city": "London"}\nprint(person["name"])\n',
        "task": "Print the city.",
        "expected": "London",
    },
    {
        "id": "length",
        "title": "Count with len",
        "explanation": (
            "len() counts the items in a string or a list. "
            'len("Python") is 6, because the word has six characters.'
        ),
        "example": 'print(len("Python"))\n',
        "starter": 'word = "Py"\nprint(len(word))\n',
        "task": "Make word the text Python, then print its length.",
        "expected": "6",
    },
    {
        "id": "methods",
        "title": "Call a text method",
        "explanation": (
            "A method is a function attached to a value with a dot. "
            "upper() returns a new string in capital letters."
        ),
        "example": 'print("ada".upper())\n',
        "starter": 'print("ada".lower())\n',
        "task": "Print ADA.",
        "expected": "ADA",
    },
    {
        "id": "remainder",
        "title": "Find the remainder",
        "explanation": (
            "% gives what is left after division. 17 % 5 is 2, "
            "because 5 goes into 17 three times with 2 left over."
        ),
        "example": "print(17 % 5)\n",
        "starter": "print(17 % 2)\n",
        "task": "Print the remainder of 17 divided by 5.",
        "expected": "2",
    },
    {
        "id": "append",
        "title": "Add to a list",
        "explanation": (
            "append() adds one item at the end of a list. "
            "The list changes in place. The new last item is index -1."
        ),
        "example": 'colors = ["red"]\ncolors.append("blue")\nprint(colors[-1])\n',
        "starter": 'colors = ["red"]\ncolors.append("green")\nprint(colors[-1])\n',
        "task": "Append blue, then print the last item.",
        "expected": "blue",
    },
    {
        "id": "slicing",
        "title": "Slice a sequence",
        "explanation": (
            "A slice takes a section of a string or a list. "
            "The start index is included and the stop index is not. "
            '"Python"[0:3] is the first three characters.'
        ),
        "example": 'print("Python"[0:2])\n',
        "starter": 'print("Python"[0:2])\n',
        "task": "Print the first three characters of Python.",
        "expected": "Pyt",
    },
    {
        "id": "comprehension",
        "title": "Build a list in one line",
        "explanation": (
            "A list comprehension builds a list from a loop written inside brackets. "
            "[n * n for n in range(1, 4)] is [1, 4, 9]."
        ),
        "example": "squares = [n * n for n in range(1, 4)]\nprint(squares)\n",
        "starter": "squares = [n for n in range(1, 4)]\nprint(squares[2])\n",
        "task": "Square each number, then print the last square.",
        "expected": "9",
    },
    {
        "id": "dictcomp",
        "title": "Build a dictionary in one line",
        "explanation": (
            "A dictionary comprehension builds key and value pairs inside curly braces. "
            "{word: len(word) for word in words} maps each word to its length."
        ),
        "example": 'words = ["Ada", "Be"]\nlengths = {word: len(word) for word in words}\nprint(lengths["Be"])\n',
        "starter": 'words = ["Ada", "Be"]\nlengths = {word: 1 for word in words}\nprint(lengths["Ada"])\n',
        "task": "Map each word to its length, then print the length of Ada.",
        "expected": "3",
    },
    {
        "id": "defaults",
        "title": "Give a parameter a default",
        "explanation": (
            "A default is the value a parameter uses when the caller leaves it out. "
            'def greet(name="Ada") lets greet() run with no argument.'
        ),
        "example": 'def greet(name="Ada"):\n    return "Hello, " + name\n\nprint(greet())\n',
        "starter": 'def greet(name="Sam"):\n    return "Hello, " + name\n\nprint(greet())\n',
        "task": "Make greet() with no argument print Hello, Ada.",
        "expected": "Hello, Ada",
    },
    {
        "id": "recursion",
        "title": "Call a function from itself",
        "explanation": (
            "A recursive function calls itself with a smaller problem, "
            "and stops at a base case. factorial(4) is 4 * 3 * 2 * 1."
        ),
        "example": "def factorial(n):\n    if n <= 1:\n        return 1\n    return n * factorial(n - 1)\n\nprint(factorial(3))\n",
        "starter": "def factorial(n):\n    if n <= 1:\n        return 1\n    return n\n\nprint(factorial(4))\n",
        "task": "Make factorial call itself, then print factorial(4).",
        "expected": "24",
    },
    {
        "id": "classes",
        "title": "Define a class",
        "explanation": (
            "A class describes objects. __init__ runs when you create one and stores "
            "values on self. Other methods use those values."
        ),
        "example": 'class Greeter:\n    def __init__(self, name):\n        self.name = name\n\n    def hello(self):\n        return "Hello, " + self.name\n\nprint(Greeter("Ada").hello())\n',
        "starter": "class Greeter:\n    def __init__(self, name):\n        self.name = name\n\n    def hello(self):\n        return self.name\n\nprint(Greeter(\"Ada\").hello())\n",
        "task": "Make hello return Hello, Ada.",
        "expected": "Hello, Ada",
    },
    {
        "id": "exceptions",
        "title": "Catch an error",
        "explanation": (
            "try runs code that might fail. except names the error to handle. "
            'int("nope") raises ValueError, and the except branch can return something else.'
        ),
        "example": 'def parse(text):\n    try:\n        return int(text)\n    except ValueError:\n        return 0\n\nprint(parse("12"))\n',
        "starter": 'def parse(text):\n    try:\n        return int(text)\n    except ValueError:\n        return -1\n\nprint(parse("nope"))\n',
        "task": "When the text is not a number, return 0.",
        "expected": "0",
    },
    {
        "id": "enumerate",
        "title": "Number the items",
        "explanation": (
            "enumerate pairs each item with a count. "
            "enumerate(names, start=1) yields 1 with the first name, then 2 with the next."
        ),
        "example": 'names = ["Ada", "Grace"]\nfor index, name in enumerate(names, start=1):\n    print(index)\n',
        "starter": 'names = ["Ada", "Grace"]\nfor index, name in enumerate(names, start=1):\n    if index == 2:\n        print(index)\n',
        "task": "When the count is 2, print the name instead of the count.",
        "expected": "Grace",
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
