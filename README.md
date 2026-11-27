# ResumeCraft — Online Resume Builder

A beginner-friendly BCA third-semester Flask project. It uses HTML, ordinary CSS, vanilla JavaScript, Python, Jinja2 and SQLite. No Java, Node.js, paid APIs, external assets or build tools are needed.

## 1. Run it in VS Code on Windows 11

1. Install Python 3.10 or newer (3.12 or 3.13 recommended). Enable the option to add Python to PATH when installing, if available.
2. Extract the ZIP, open the `ResumeCraft` folder in VS Code, and open a new **Command Prompt** terminal (Terminal > New Terminal > select Command Prompt). The terminal must be in the folder containing `app.py`.
3. Run these commands one at a time:

```bat
python --version
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
python app.py
```

4. Open `http://127.0.0.1:5000/` in Chrome or Edge. Leave the terminal running. Press Ctrl+C in the terminal to stop the server.

The database is automatically created as `database.db` in the project folder. Register your own account. There is no default password or pre-existing account.

### Secret key (optional for a local demo)

The app generates a random secret key at startup when no key is configured. This is safe for a local demo, but restarting the server signs users out. Saved accounts and resumes are not lost. To keep sessions valid across restarts, generate a random key once:

```bat
python -c "import secrets; print(secrets.token_hex(32))"
```

Copy that output and set it in the same Command Prompt terminal before running the app:

```bat
set RESUME_SECRET_KEY=PASTE_YOUR_RANDOM_KEY_HERE
python app.py
```

Do not share your real key or commit it to Git. The `set` command lasts only for that terminal session. In PowerShell, activate with `venv\Scripts\Activate.ps1` and set the key with `$env:RESUME_SECRET_KEY = 'your-key'` instead. If PowerShell blocks activation, use Command Prompt or run `venv\Scripts\python.exe -m pip install -r requirements.txt` and `venv\Scripts\python.exe app.py` without activating.

## 2. Demonstration workflow

Open the homepage, register using a fictional email, log in, create a resume, click Load sample data and accept the confirmation. Change the template, heading colour and font size; add a second education/project entry. Save the resume. Open Dashboard, View, Edit and then save again. Click Download PDF, select **Save as PDF** or **Microsoft Print to PDF**, paper A4, disable browser headers and footers, and save. If needed, enable background graphics to keep coloured template blocks. Delete a disposable resume only after confirming.

The editor's Download PDF uses currently entered information, even if it has not been saved. Save separately to retain changes. A saved resume can also be printed from the View page. The screen preview adapts to the available width; the PDF uses actual A4 dimensions, so line wrapping can differ slightly.

## 3. Files

- `app.py`: routes, validation, login sessions, CRUD and CSRF protection.
- `database.py`: SQLite connection and automatic table setup.
- `templates/`: HTML pages using Jinja inheritance; `_template_cards.html` avoids repeating the template gallery markup.
- `static/css/style.css`: shared website appearance and responsive layout.
- `static/css/resume.css`: three resume layouts and print styling.
- `static/js/script.js`: live preview, dynamic fields, sample data, customization and print/confirmation buttons.
- `test_app.py`: small automated Flask test suite, separate database per test.
- `PROJECT_REPORT.md`: academic documentation, diagrams, 25 viva questions.
- `CODE_GUIDE.md`: teacher-style overview and line-by-line source reference.
- `requirements.txt`: Flask and its automatically installed dependencies (including Werkzeug and Jinja2).
- `.gitignore`: excludes private local data, environment and cached files.

## 4. Run tests

With the virtual environment active:

```bat
python -m unittest -v
```

The test module checks registration, password hashing, login/logout, CRUD, resume ownership, CSRF and invalid data. Tests are provided but could not be executed in the build environment because Flask/Werkzeug were absent and package installation was blocked. The SQLite schema and Jinja pages were checked separately; Chromium tests on rendered fixture pages verified frontend interactions, mobile width and A4 PDF output. Run the Flask tests and follow the demonstration workflow on your laptop before submission.

## 5. Common errors

| Error | Fix |
|---|---|
| `python is not recognized` | Install Python or try `py` instead of `python`. |
| `No module named flask` | Activate venv and run `python -m pip install -r requirements.txt`. |
| `can't open file app.py` | Open the actual project folder in VS Code; run `dir` to confirm app.py exists. |
| Address already in use | Stop the other Flask server, or use `python -m flask --app app run --port 5001`. |
| Invalid form token | Reload page and log in again if the server restarted. |
| PDF includes browser URL | Disable Headers and footers in the print dialog. |
| Page is blank or no preview | Enable JavaScript; refresh the page. |

## 6. Limitations

This is a local educational project, not a production-hosted job platform. There is no password reset, email verification, autosave, AI scoring or cloud backup. The print dialog handles PDF export (not a one-click server-generated file). Three templates share one HTML renderer and use CSS layouts. Keep a backup of the database if you need saved resumes. Never use real private personal details during a classroom demo.
