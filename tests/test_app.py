import runpy
from pathlib import Path

from app import greet


def test_greet():
    assert greet("World") == "Hello, World from Taha Ramadan!"


def test_greet_accepts_another_name():
    assert greet("Beirut") == "Hello, Beirut from Taha Ramadan!"


def test_run_as_script(capsys):
    app = Path(__file__).resolve().parents[1] / "app.py"
    runpy.run_path(str(app), run_name="__main__")
    assert capsys.readouterr().out == "Hello, World from Taha Ramadan!\n"
