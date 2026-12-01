#!/usr/bin/env python3
"""Tests for hello.py."""

import io
import unittest
from contextlib import redirect_stdout

from hello import main


class HelloWorldTest(unittest.TestCase):
    def test_main_prints_hello_world(self) -> None:
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            main()
        self.assertEqual(buffer.getvalue(), "Hello, World!\n")


if __name__ == "__main__":
    unittest.main()
