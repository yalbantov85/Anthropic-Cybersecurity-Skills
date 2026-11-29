"""Checks for the lesson runner and the local HTTP API."""

import json
import os
import threading
import unittest
import urllib.request
from http.server import ThreadingHTTPServer

import server
from lessons import LESSONS, lesson_by_id
from runner import outputs_match, run_python, validate_source

SOLUTIONS = {
    "print": 'print("Hello, Python")\n',
    "names": 'name = "Ada"\nprint(name)\n',
    "numbers": "print(40 + 2)\n",
    "strings": 'greeting = "Hello" + " " + "world"\nprint(greeting)\n',
    "lists": "numbers = [1, 2, 3]\nprint(numbers[-1])\n",
    "decisions": 'n = 5\nif n > 0:\n    print("positive")\n',
    "loops": "for n in range(1, 4):\n    print(n)\n",
    "functions": "def double(n):\n    return n * 2\n\nprint(double(21))\n",
    "else": 'n = 0\nif n > 0:\n    print("positive")\nelse:\n    print("not positive")\n',
    "elif": 'score = 85\nif score >= 90:\n    print("A")\nelif score >= 80:\n    print("B")\nelse:\n    print("C")\n',
    "while": "n = 1\nwhile n <= 3:\n    print(n)\n    n = n + 1\n",
    "dictionaries": 'person = {"name": "Ada", "city": "London"}\nprint(person["city"])\n',
    "length": 'word = "Python"\nprint(len(word))\n',
    "methods": 'print("ada".upper())\n',
    "remainder": "print(17 % 5)\n",
    "append": 'colors = ["red"]\ncolors.append("blue")\nprint(colors[-1])\n',
    "slicing": 'print("Python"[0:3])\n',
    "comprehension": "squares = [n * n for n in range(1, 4)]\nprint(squares[2])\n",
    "dictcomp": 'words = ["Ada", "Be"]\nlengths = {word: len(word) for word in words}\nprint(lengths["Ada"])\n',
    "defaults": 'def greet(name="Ada"):\n    return "Hello, " + name\n\nprint(greet())\n',
    "recursion": "def factorial(n):\n    if n <= 1:\n        return 1\n    return n * factorial(n - 1)\n\nprint(factorial(4))\n",
    "classes": 'class Greeter:\n    def __init__(self, name):\n        self.name = name\n\n    def hello(self):\n        return "Hello, " + self.name\n\nprint(Greeter("Ada").hello())\n',
    "exceptions": 'def parse(text):\n    try:\n        return int(text)\n    except ValueError:\n        return 0\n\nprint(parse("nope"))\n',
    "enumerate": 'names = ["Ada", "Grace"]\nfor index, name in enumerate(names, start=1):\n    if index == 2:\n        print(name)\n',
}


class ValidateTests(unittest.TestCase):
    def test_empty_program_is_rejected(self):
        self.assertIn("few lines", validate_source("   \n"))

    def test_import_is_rejected(self):
        message = validate_source("import os\nprint(os.getcwd())\n")
        self.assertIn("Imports are not available", message)

    def test_class_init_is_allowed(self):
        message = validate_source(
            "class Box:\n    def __init__(self, n):\n        self.n = n\nprint(Box(1).n)\n"
        )
        self.assertIsNone(message)

    def test_dunder_attribute_is_rejected(self):
        message = validate_source("print(print.__class__)\n")
        self.assertIn("not available", message)

    def test_syntax_error_is_reported(self):
        message = validate_source("print(\n")
        self.assertIn("Syntax error", message)


class RunTests(unittest.TestCase):
    def test_each_solution_matches_its_goal(self):
        self.assertEqual(set(SOLUTIONS), {lesson["id"] for lesson in LESSONS})
        for lesson_id, source in SOLUTIONS.items():
            lesson = lesson_by_id(lesson_id)
            result = run_python(source)
            self.assertTrue(result["ok"], result["stderr"])
            self.assertTrue(
                outputs_match(result["stdout"], lesson["expected"]),
                f"{lesson_id}: {result['stdout']!r}",
            )

    def test_starters_do_not_already_pass(self):
        for lesson in LESSONS:
            result = run_python(lesson["starter"])
            self.assertFalse(
                result["ok"] and outputs_match(result["stdout"], lesson["expected"]),
                lesson["id"],
            )

    def test_infinite_loop_times_out(self):
        result = run_python("while True:\n    pass\n", timeout=1.2)
        self.assertTrue(result["timed_out"])
        self.assertIn("too long", result["stderr"])

    def test_shell_metacharacters_stay_inside_python(self):
        result = run_python('print("ok; $(not-a-shell)")\n')
        self.assertTrue(result["ok"], result["stderr"])
        self.assertEqual(result["stdout"].strip(), "ok; $(not-a-shell)")


class ApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.httpd = ThreadingHTTPServer(("127.0.0.1", 0), server.Handler)
        cls.port = cls.httpd.server_address[1]
        cls.thread = threading.Thread(target=cls.httpd.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()
        cls.httpd.server_close()

    def _request(self, method, path, payload=None):
        data = None
        headers = {}
        if payload is not None:
            data = json.dumps(payload).encode("utf-8")
            headers["Content-Type"] = "application/json"
        request = urllib.request.Request(
            f"http://127.0.0.1:{self.port}{path}",
            data=data,
            headers=headers,
            method=method,
        )
        with urllib.request.urlopen(request) as response:
            body = response.read().decode("utf-8")
            return response.status, json.loads(body) if path.startswith("/api/") else body

    def test_lessons_and_check(self):
        status, page = self._request("GET", "/")
        self.assertEqual(status, 200)
        self.assertIn("Learn Python", page)
        status, payload = self._request("GET", "/api/lessons")
        self.assertEqual(status, 200)
        self.assertEqual(payload["count"], len(LESSONS))
        self.assertNotIn("solution", payload["lessons"][0])
        status, checked = self._request(
            "POST",
            "/api/check",
            {"lesson_id": "numbers", "code": SOLUTIONS["numbers"]},
        )
        self.assertEqual(status, 200)
        self.assertTrue(checked["passed"])
        self.assertEqual(checked["expected"], "42")

    def test_path_escape_is_not_a_file(self):
        self.assertIsNone(server.static_file("/../runner.py"))
        self.assertIsNone(server.static_file("/../../README.md"))


if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    unittest.main()
