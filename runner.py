import runpy, traceback, sys
try:
    runpy.run_path(r"d:\\mini project\\main.py", run_name="__main__")
except Exception:
    traceback.print_exc()
    sys.exit(1)
