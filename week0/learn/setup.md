# Setup guide 🛠️

From zero to a working setup in about an hour. Do the steps in order. If something breaks, don't worry: post a screenshot in the group.

Commands go in a **terminal**: *PowerShell* on Windows, *Terminal* on Mac and Linux. Later you'll use the terminal inside VS Code.

---

## 1. Make a GitHub account
GitHub is where the project lives and where you'll save your work.

1. Go to [github.com](https://github.com) → **Sign up**.
2. Use an email you check. A simple username is best (you'll type it often).

## 2. Install Git
Git tracks changes to your code and sends them to GitHub.

- **Windows:** download from [git-scm.com](https://git-scm.com/downloads) and install. The default options are fine.
- **Mac:** open Terminal and run `git --version`. If Git isn't installed, macOS offers to install it: click **Install**.
- **Linux (Ubuntu):** `sudo apt install git`

Check it worked: `git --version`

Then tell Git who you are (use your GitHub email):
```
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

## 3. Install Python
Get version **3.11 or newer**.

- **Windows:** download from [python.org](https://www.python.org/downloads/). In the installer, **tick "Add python.exe to PATH"** before clicking Install.
- **Mac:** download the macOS installer from [python.org](https://www.python.org/downloads/) and run it.
- **Linux (Ubuntu):** `sudo apt install python3 python3-venv python3-pip`

Check it worked: `python --version` on Windows, `python3 --version` on Mac and Linux.

## 4. Install VS Code
1. Download from [code.visualstudio.com](https://code.visualstudio.com/) and install.
2. Open VS Code → Extensions (the four-squares icon on the left) → install **Python** and **Jupyter** (both by Microsoft).

## 5. Fork the project
A fork is your own copy of the project on GitHub.

1. Open [github.com/MaulikJain07/making-markets](https://github.com/MaulikJain07/Market-Making---WIDS-26).
2. Click **Fork** (top right) → **Create fork**.

## 6. Clone your fork with VS Code
Cloning downloads your fork to your laptop.

1. In VS Code: `Ctrl+Shift+P` (`Cmd+Shift+P` on Mac) → type **Git: Clone** → **Clone from GitHub**.
2. Sign in to GitHub when asked. This also lets you push later without passwords.
3. Pick `your-username/Market-Making---WIDS-26`, choose a folder, then click **Open**.

## 7. Install the libraries
Open the terminal inside VS Code: **Terminal → New Terminal**. Then run these one at a time.

**Windows**
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```
If activation says *"running scripts is disabled"*, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, answer `Y`, and try again.

**Mac / Linux**
```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

`.venv` is a private Python just for this project, so nothing clashes with the rest of your laptop. You'll see `(.venv)` at the start of the terminal line when it's active. Run the activate line again whenever you open a new terminal.

Finally, tell VS Code to use it: `Ctrl+Shift+P` → **Python: Select Interpreter** → pick the one with `.venv`.

Tip: `.md` files (like this guide) open as formatted pages in VS Code. You won't need to edit them.

## 8. Check everything works
```
python week0/checks/check_setup.py
```
You should see **"You're all set! 🎉"**. If not, the message tells you what's missing.

## 9. Your first push
Make a small change: open `week0/tasks/answers.txt` and type your name after `Name:`. Then:
```
git add .
git commit -m "My first commit"
git push
```
Refresh your fork on GitHub: your change is there. That's the whole loop you'll use every week. 🚀

---

### Git, the only commands you need for now

| Command | What it does |
|---|---|
| `git status` | Shows what you've changed |
| `git add .` | Selects all your changes to save |
| `git commit -m "message"` | Saves them with a short note |
| `git push` | Sends them to your fork on GitHub |

Want more? [GitHub's Git cheat sheet](https://education.github.com/git-cheat-sheet-education.pdf) fits on one page.
