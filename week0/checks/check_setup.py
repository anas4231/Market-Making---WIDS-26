"""Run with:  python week0/checks/check_setup.py"""

import sys

ok = True
print(f"Python {sys.version.split()[0]}")
if sys.version_info < (3, 9):
    print("❌ Please install Python 3.11 or newer (see setup.md, step 3)")
    ok = False

for name in ["numpy", "pandas", "matplotlib", "pytest"]:
    try:
        module = __import__(name)
        print(f"✅ {name} {module.__version__}")
    except ImportError:
        print(f"❌ {name} is missing. Activate .venv, then run: pip install -r requirements.txt")
        ok = False

print("\nYou're all set! 🎉" if ok else "\nAlmost there: fix the ❌ lines above, then run this again.")
