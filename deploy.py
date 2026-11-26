import argparse
import io
import runpy
import shutil
import tempfile
from contextlib import redirect_stdout
from pathlib import Path

from app import greet


def deploy(destination: Path) -> Path:
    source = Path(__file__).resolve().with_name("app.py")
    destination.mkdir(parents=True, exist_ok=True)
    installed = destination / source.name

    with tempfile.TemporaryDirectory(dir=destination) as staging:
        staged = Path(staging) / source.name
        shutil.copyfile(source, staged)
        output = io.StringIO()
        with redirect_stdout(output):
            runpy.run_path(str(staged), run_name="__main__")
        if output.getvalue().strip() != greet("World"):
            raise RuntimeError("The staged app failed its smoke test.")
        staged.replace(installed)

    print(f"Deployed application to {installed}")
    return installed


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Deploy app.py to a local directory.",
    )
    parser.add_argument("destination", type=Path)
    deploy(parser.parse_args().destination.resolve())
