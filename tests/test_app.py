import subprocess
import sys
from pathlib import Path

from app import greet


def test_greet():
    assert greet("World") == "Hello, World from Taha Ramadan!"


def test_greet_accepts_another_name():
    assert greet("Beirut") == "Hello, Beirut from Taha Ramadan!"


def test_run_as_script():
    app = Path(__file__).resolve().parents[1] / "app.py"
    result = subprocess.run(
        [sys.executable, str(app)],
        check=True,
        capture_output=True,
        text=True,
    )
    assert result.stdout.strip() == "Hello, World from Taha Ramadan!"
