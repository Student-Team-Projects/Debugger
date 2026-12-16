import sys, os
from pathlib import Path

project_dir = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(project_dir))

from python_library.debug import debug

debug_active_flag = True


@debug
def child():
    sys.stdout.write("Hel")
    sys.stdout.write("lo ")
    sys.stdout.write("world")
    sys.stdout.write("\n")
    sys.stdout.write("Second\nThird\n")
    print("Four\nFive")
    sys.stdout.write("Six")

@debug
def parent():
    print("parent started")
    child()
    print("parent finished")


parent()