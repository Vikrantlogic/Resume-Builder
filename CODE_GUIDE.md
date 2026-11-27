# ResumeCraft — teacher-style code guide

Read this after running the website. Start with the big picture, then use the numbered line-by-line reference. Each number matches the corresponding source file shipped in the ZIP. Even comments, closing braces and blank lines are included. The optional test file introduces a small class solely because Python's unittest framework uses classes; the application itself uses ordinary functions.

## Lesson 1: how the files communicate

`python app.py` creates the Flask application and calls `init_db()` from database.py. The database file contains two tables. Opening the URL sends a GET request. Flask calls the route function and Jinja fills HTML templates; the browser then reads CSS and JavaScript. On a registration POST, Flask reads `request.form`, validates the values, hashes the password and inserts a row. On login, Flask checks the password hash and stores user ID in a signed session cookie. A dashboard GET queries only the logged-in user's resumes.

In the editor, each input has a `data-field` or `data-key`. The JavaScript `readData()` collects those values into an object. `renderResume()` creates headings, paragraphs and section containers. The browser does not send a server request for each keystroke. When Save is clicked, the form submits title, template, colour, font size, CSRF token and hidden JSON. Python validates the JSON and uses INSERT for a new row or UPDATE for an existing one. Flask then redirects to the saved editor. View loads saved JSON from SQLite; Delete sends a POST with the ID and token. PDF export calls `window.print()`; CSS hides all non-resume elements and sets A4 paper dimensions.

## Lesson 2: JSON, SQL and security

A dictionary is like a labeled box. `data = {'name': 'Aarav', 'skills': ['Python', 'HTML']}` is a Python object. `json.dumps(data)` converts it to a string, e.g. `{"name": "Aarav", "skills": ["Python", "HTML"]}`, which SQLite can store in a TEXT column. `json.loads()` reverses the process. JavaScript has the corresponding `JSON.stringify()` and `JSON.parse()` functions. JSON keeps repeated fields together without separate tables.

The `users.id` primary key identifies an account. `resumes.user_id` is a foreign key referencing it. One user can have many resumes. `SELECT` reads, `INSERT` creates, `UPDATE` modifies and `DELETE` removes records. Question marks in SQL mean values are supplied separately, which helps prevent SQL injection. A Flask session remembers who is logged in using a signed (not encrypted) browser cookie. A password hash is a one-way representation rather than plaintext; Werkzeug verifies submitted passwords against it. CSRF protection uses a random token in the session and each form. Resume ownership is checked by querying both IDs. The browser renders user text via `textContent` instead of unsafe HTML.

## Lesson 3: common syntax

Python indentation defines blocks; `def` declares a function, `return` hands back a value, `if/elif/else` selects a branch, and `for` repeats code. A Flask route decorator registers the URL before a function. `with` manages a resource and can commit or roll back a transaction. JavaScript uses `const` for a binding that is not reassigned, objects for key/value data, arrays for multiple items, `{}` for blocks/objects, `[]` for arrays, `===` for strict equality and `=>` for short functions. HTML tags wrap content; `class` attaches CSS rules and `id` uniquely identifies an element. Jinja `{% ... %}` executes template instructions and `{{ ... }}` prints an escaped value. CSS selects elements and assigns properties; `@media` changes rules for mobile or print.

## Lesson 4: follow the actual source, line by line

The source excerpts below are copied from the delivered files. Read each code line and its explanation together. Compact HTML/CSS lines can contain multiple tags or declarations; their explanations identify the controls, layout and template operations.


## app.py

**Line 1** — `"""ResumeCraft: Flask routes, authentication and resume CRUD."""`  
Module description; explains what app.py is responsible for.

**Line 2** — `import json`  
Import JSON conversion functions so dictionaries can be saved as text.

**Line 3** — `import os`  
Import operating-system helpers for reading environment variables.

**Line 4** — `import re`  
Import regular expressions to check email and hexadecimal colour format.

**Line 5** — `import secrets`  
Import secure random generation and constant-time token comparison.

**Line 6** — `import sqlite3`  
Import SQLite so registration can catch duplicate-email database errors.

**Line 7** — `from contextlib import closing`  
Import closing, a helper that closes a database connection automatically when a with block finishes.

**Line 8** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 9** — `from flask import Flask, abort, flash, redirect, render_template, request, session, url_for`  
Import Flask (application), abort (HTTP error), flash (one-time message), redirect (new URL response), render_template (HTML rendering), request (incoming data), session (signed cookie state), and url_for (route URL builder).

**Line 10** — `from werkzeug.security import check_password_hash, generate_password_hash`  
Import Werkzeug functions to hash passwords and compare passwords against hashes.

**Line 11** — `from database import connect, init_db`  
Import our own database connection and initialization functions.

**Line 12** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 13** — `app = Flask(__name__)`  
Create the Flask application. __name__ helps locate templates and static files.

**Line 14** — `# For a classroom demo, generate a key if no environment variable is set.`  
Comment for the programmer: For a classroom demo, generate a key if no environment variable is set.. It is not executed.

**Line 15** — `app.secret_key = os.environ.get('RESUME_SECRET_KEY') or secrets.token_hex(32)`  
Read RESUME_SECRET_KEY from the environment; if missing, generate a random 32-byte key in hexadecimal. Flask uses it to sign the session cookie.

**Line 16** — `app.config.update(SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE='Lax',`  
Configure the cookie to be inaccessible to JavaScript and restrict cross-site sending.

**Line 17** — `MAX_CONTENT_LENGTH=512 * 1024)`  
Finish configuration with a maximum request body size of 512 KiB.

**Line 18** — `init_db()`  
Create the database tables automatically before routes are used.

**Line 19** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 20** — `TEMPLATES = ('classic', 'modern', 'professional')`  
Tuple of the three allowed template names.

**Line 21** — `TEXT_FIELDS = ('name', 'email', 'phone', 'location', 'linkedin', 'github',`  
Start a tuple listing permitted simple resume field keys.

**Line 22** — `'objective', 'technical', 'soft', 'languages')`  
Continue the tuple with objective, skills and languages.

**Line 23** — `GROUPS = {`  
Start a dictionary mapping repeatable section names to allowed field tuples.

**Line 24** — `'education': ('school', 'degree', 'year', 'grade'),`  
Education fields: school, degree, year and grade.

**Line 25** — `'projects': ('name', 'description', 'technologies'),`  
Project fields: name, description and technologies.

**Line 26** — `'experience': ('company', 'position', 'duration', 'description'),`  
Work fields: company, position, duration and description.

**Line 27** — `'certifications': ('name', 'issuer')`  
Certification fields: name and issuer.

**Line 28** — `}`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 29** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 30** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 31** — `def blank_resume():`  
Define a helper returning a fresh empty resume dictionary.

**Line 32** — `data = {key: '' for key in TEXT_FIELDS}`  
Dictionary comprehension: for each simple field, create a key with an empty string as its value.

**Line 33** — `for group in GROUPS:`  
Loop through each section name in GROUPS.

**Line 34** — `data[group] = []`  
Store an empty list for every repeatable section.

**Line 35** — `return data`  
Return the complete new dictionary to the caller.

**Line 36** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 37** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 38** — `def clean_resume(raw):`  
Define a function that validates and normalizes submitted resume data.

**Line 39** — `"""Accept only known fields, strings and up to 20 entries per section."""`  
Docstring states the validation rules.

**Line 40** — `if not isinstance(raw, dict):`  
Check whether raw is a dictionary; other JSON types are not allowed.

**Line 41** — `raise ValueError('Invalid resume data.')`  
Raise an exception when the object has the wrong type.

**Line 42** — `data = blank_resume()`  
Create a safe empty output dictionary; unknown input keys will not be copied.

**Line 43** — `for key in TEXT_FIELDS:`  
Loop through permitted text fields only.

**Line 44** — `value = raw.get(key, '')`  
Retrieve a field from the submitted dictionary; use empty text if absent.

**Line 45** — `if not isinstance(value, str) or len(value) > 3000:`  
Reject values that are not strings or exceed 3000 characters.

**Line 46** — `raise ValueError('Invalid or overly long text field.')`  
Raise a ValueError so the editor can reject the save.

**Line 47** — `data[key] = value.strip()`  
Strip whitespace from both ends of the string and assign it to the safe dictionary.

**Line 48** — `for group, fields in GROUPS.items():`  
Loop through section names and their permitted field names using items().

**Line 49** — `rows = raw.get(group, [])`  
Get the list of submitted entries, defaulting to an empty list.

**Line 50** — `if not isinstance(rows, list) or len(rows) > 20:`  
Check the value is a list and has no more than 20 entries.

**Line 51** — `raise ValueError('A section may contain at most 20 entries.')`  
Reject an invalid section with a ValueError.

**Line 52** — `for row in rows:`  
Loop over each entry in the submitted list.

**Line 53** — `if not isinstance(row, dict):`  
Check that the entry itself is a dictionary.

**Line 54** — `raise ValueError('Invalid section entry.')`  
Reject invalid row structures.

**Line 55** — `entry = {}`  
Create a new empty entry dictionary.

**Line 56** — `for field in fields:`  
Loop through the allowed fields for this group.

**Line 57** — `value = row.get(field, '')`  
Read each field or use an empty string.

**Line 58** — `if not isinstance(value, str) or len(value) > 3000:`  
Check the field is text and within the length limit.

**Line 59** — `raise ValueError('Invalid or overly long section field.')`  
Reject invalid or oversized row text.

**Line 60** — `entry[field] = value.strip()`  
Store the trimmed field in the new entry.

**Line 61** — `if any(entry.values()):`  
any() checks whether at least one entry value is nonempty.

**Line 62** — `data[group].append(entry)`  
Append only nonempty rows to the cleaned list.

**Line 63** — `return data`  
Return the fully validated resume data.

**Line 64** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 65** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 66** — `@app.context_processor`  
Flask runs a context processor before rendering templates; it adds shared variables to their context.

**Line 67** — `def template_helpers():`  
Define that context processor function.

**Line 68** — `# Make the same CSRF token available to every HTML form.`  
Comment for the programmer: Make the same CSRF token available to every HTML form.. It is not executed.

**Line 69** — `if 'csrf' not in session:`  
Check whether a random CSRF token already exists in the session.

**Line 70** — `session['csrf'] = secrets.token_hex(24)`  
Create a 24-byte random token if missing.

**Line 71** — `return {'csrf_token': session['csrf']}`  
Return a dictionary exposing the token to Jinja as csrf_token.

**Line 72** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 73** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 74** — `@app.before_request`  
Register a function that runs before each request.

**Line 75** — `def protect_forms():`  
Define the global form protection function.

**Line 76** — `if request.method == 'POST':`  
Apply the check only to POST requests, which can change server state.

**Line 77** — `expected = session.get('csrf', '')`  
Read the expected token from the user's session.

**Line 78** — `received = request.form.get('csrf_token', '')`  
Read the token submitted by the HTML form.

**Line 79** — `if not expected or not secrets.compare_digest(expected, received):`  
Reject missing tokens or unequal tokens; compare_digest compares the values safely.

**Line 80** — `abort(400, description='Invalid form token. Reload the page and try again.')`  
Stop the request with HTTP 400 and a helpful error message.

**Line 81** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 82** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 83** — `@app.route('/')`  
Register the root URL as a GET route.

**Line 84** — `def home():`  
Define the homepage handler.

**Line 85** — `return render_template('index.html')`  
Render index.html and return its HTML to the browser.

**Line 86** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 87** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 88** — `@app.route('/templates')`  
Register the template gallery URL.

**Line 89** — `def gallery():`  
Define the gallery handler.

**Line 90** — `return render_template('gallery.html')`  
Render the gallery template.

**Line 91** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 92** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 93** — `@app.route('/about')`  
Register the about-page URL.

**Line 94** — `def about():`  
Define the about-page handler.

**Line 95** — `return render_template('about.html')`  
Render the about template.

**Line 96** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 97** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 98** — `@app.route('/register', methods=['GET', 'POST'])`  
Map /register to a route accepting GET and POST.

**Line 99** — `def register():`  
Define the registration function.

**Line 100** — `if request.method == 'POST':`  
Run registration logic only when the user submits the form.

**Line 101** — `name = request.form.get('name', '').strip()`  
Read the name and remove leading/trailing whitespace.

**Line 102** — `email = request.form.get('email', '').strip().lower()`  
Read the email, trim spaces and convert it to lowercase for consistent lookup.

**Line 103** — `password = request.form.get('password', '')`  
Read the password without trimming it.

**Line 104** — `confirm = request.form.get('confirm', '')`  
Read the confirmation password.

**Line 105** — `if not name or len(name) > 100 or len(email) > 254 or not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+', email):`  
Validate name length, email length and a basic email pattern; the pattern requires characters before/after @ and a dotted suffix.

**Line 106** — `flash('Enter a valid name and email.', 'error')`  
Queue an error message when name or email is invalid.

**Line 107** — `elif not 8 <= len(password) <= 128 or password != confirm:`  
Otherwise reject passwords outside 8–128 characters or unequal confirmation.

**Line 108** — `flash('Passwords must match and contain 8–128 characters.', 'error')`  
Queue the password-specific error.

**Line 109** — `else:`  
Otherwise, all basic validations passed.

**Line 110** — `try:`  
Start a try block because the insert might violate the unique email constraint.

**Line 111** — `with closing(connect()) as db, db:`  
Open a connection, automatically close it, and use its transaction context to commit or roll back.

**Line 112** — `db.execute('INSERT INTO users (name, email, password) VALUES (?, ?, ?)',`  
Insert a user row; question marks are SQL parameters rather than string concatenation.

**Line 113** — `(name, email, generate_password_hash(password)))`  
Supply the name, normalized email and a Werkzeug-generated password hash.

**Line 114** — `flash('Account created. Please log in.', 'success')`  
Queue a success message to show on the next page.

**Line 115** — `return redirect(url_for('login'))`  
Redirect the browser to the login route after successful registration.

**Line 116** — `except sqlite3.IntegrityError:`  
Catch the SQLite integrity error raised for a duplicate unique email.

**Line 117** — `flash('That email is already registered.', 'error')`  
Tell the user that email is already registered.

**Line 118** — `return render_template('register.html')`  
Render registration form for GET or after invalid submission.

**Line 119** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 120** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 121** — `@app.route('/login', methods=['GET', 'POST'])`  
Register login for GET and POST requests.

**Line 122** — `def login():`  
Define login function.

**Line 123** — `if request.method == 'POST':`  
Check if this request submitted the login form.

**Line 124** — `email = request.form.get('email', '').strip().lower()`  
Read and normalize the email.

**Line 125** — `password = request.form.get('password', '')`  
Read the password as entered.

**Line 126** — `with closing(connect()) as db:`  
Open a database connection and ensure it is closed afterward.

**Line 127** — `user = db.execute('SELECT * FROM users WHERE email = ?', (email,)).fetchone()`  
Search for the matching email using a parameter; fetchone returns one row or None.

**Line 128** — `if user and len(password) <= 128 and check_password_hash(user['password'], password):`  
Verify a matching user exists, password is within the limit, and the password matches the stored hash.

**Line 129** — `pending_template = session.get('pending_template')`  
Remember a template choice made before login.

**Line 130** — `session.clear()`  
Clear the old session, including the old CSRF token.

**Line 131** — `session['user_id'] = user['id']`  
Store the authenticated user ID in the session.

**Line 132** — `session['name'] = user['name']`  
Store the user's display name in the session.

**Line 133** — `if pending_template in TEMPLATES:`  
Check whether a remembered template name is valid.

**Line 134** — `return redirect(url_for('new_resume', template=pending_template))`  
Redirect directly to the new editor with that template if one was selected.

**Line 135** — `return redirect(url_for('dashboard'))`  
Otherwise redirect to the dashboard.

**Line 136** — `flash('Incorrect email or password.', 'error')`  
Queue an error when credentials are invalid.

**Line 137** — `return render_template('login.html')`  
Render the login page for GET or after failed login.

**Line 138** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 139** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 140** — `@app.post('/logout')`  
Register a POST-only logout URL.

**Line 141** — `def logout():`  
Define the logout handler.

**Line 142** — `session.clear()`  
Remove session information, ending the login.

**Line 143** — `return redirect(url_for('home'))`  
Redirect to the homepage.

**Line 144** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 145** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 146** — `@app.route('/dashboard')`  
Register the dashboard GET URL.

**Line 147** — `def dashboard():`  
Define dashboard function.

**Line 148** — `if 'user_id' not in session:`  
Check if the session lacks an authenticated user ID.

**Line 149** — `return redirect(url_for('login'))`  
Send unauthenticated visitors to login.

**Line 150** — `with closing(connect()) as db:`  
Open a database connection for the query.

**Line 151** — `resumes = db.execute('SELECT * FROM resumes WHERE user_id = ? ORDER BY updated_at DESC, id DESC',`  
Select only resumes belonging to the user; newest updated entries first.

**Line 152** — `(session['user_id'],)).fetchall()`  
Bind the current user ID and retrieve all matching rows as a list.

**Line 153** — `return render_template('dashboard.html', resumes=resumes)`  
Pass that list to the dashboard template for its Jinja loop.

**Line 154** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 155** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 156** — `def owned_resume(resume_id):`  
Define a helper that finds a resume owned by the current user.

**Line 157** — `# Check the ID AND the owner, not just the resume ID.`  
Comment for the programmer: Check the ID AND the owner, not just the resume ID.. It is not executed.

**Line 158** — `with closing(connect()) as db:`  
Open a connection and close it automatically.

**Line 159** — `row = db.execute('SELECT * FROM resumes WHERE id = ? AND user_id = ?',`  
Query using BOTH resume ID and user ID to prevent accessing another user's resume.

**Line 160** — `(resume_id, session['user_id'])).fetchone()`  
Bind both values and fetch at most one record.

**Line 161** — `if row is None:`  
Check if the query returned no record.

**Line 162** — `abort(404)`  
Return HTTP 404 so private resume IDs cannot be used to read someone else's content.

**Line 163** — `return row`  
Return the owned SQLite row.

**Line 164** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 165** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 166** — `def read_form():`  
Define a helper that reads and validates settings from the submitted editor form.

**Line 167** — `title = request.form.get('title', '').strip()`  
Read and trim the resume title.

**Line 168** — `template = request.form.get('template', 'classic')`  
Read selected template, using classic as a default.

**Line 169** — `color = request.form.get('color', '#244e91')`  
Read heading colour, with a blue default.

**Line 170** — `size = int(request.form.get('font_size', '12'))`  
Convert the font-size string to an integer; invalid conversion raises ValueError.

**Line 171** — `if not title or len(title) > 100 or template not in TEMPLATES:`  
Check title is nonempty, at most 100 characters and template is on the allowed list.

**Line 172** — `raise ValueError('Enter a title and select a valid template.')`  
Reject invalid titles or templates.

**Line 173** — `if not re.fullmatch(r'#[0-9a-fA-F]{6}', color) or not 10 <= size <= 14:`  
Require a six-digit hexadecimal colour and a font size of 10–14 points.

**Line 174** — `raise ValueError('Invalid customization settings.')`  
Reject invalid appearance settings.

**Line 175** — `data = clean_resume(json.loads(request.form.get('resume_data', '')))`  
Read hidden JSON field, convert text to Python objects with loads(), then validate every field.

**Line 176** — `return title, json.dumps(data, ensure_ascii=False), template, color, size`  
Return five values in a tuple; dumps() turns the cleaned dictionary into JSON text, preserving Unicode.

**Line 177** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 178** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 179** — `def editor(resume_id=None):`  
Define shared editor function; resume_id defaults to None for a new resume.

**Line 180** — `if 'user_id' not in session:`  
Check login before any private editor access.

**Line 181** — `return redirect(url_for('login'))`  
Redirect unauthenticated visitors to login.

**Line 182** — `if resume_id is None:`  
If no resume ID is supplied, initialize a new resume.

**Line 183** — `template = request.args.get('template', 'classic')`  
Read optional template name from query parameters.

**Line 184** — `if template not in TEMPLATES:`  
Check the template against the allowed list.

**Line 185** — `template = 'classic'`  
Fall back to classic if unknown.

**Line 186** — `resume = {'title': 'My Resume', 'template': template, 'color': '#202630' if template == 'classic' else '#244e91', 'font_size': 12}`  
Make the default settings dictionary; classic defaults to near-black, other templates to blue.

**Line 187** — `data = blank_resume()`  
Start with empty resume sections.

**Line 188** — `else:`  
Otherwise this is an existing resume.

**Line 189** — `resume = owned_resume(resume_id)`  
Look up the owned resume record.

**Line 190** — `data = json.loads(resume['resume_data'])`  
Convert its saved JSON string back into a Python dictionary.

**Line 191** — `if request.method == 'POST':`  
Check whether the editor has received a POST form submission.

**Line 192** — `try:`  
Begin handling possible validation errors.

**Line 193** — `values = read_form()`  
Call read_form and store the validated tuple.

**Line 194** — `except (ValueError, TypeError):`  
Catch incorrect data and type errors (including JSON decoding errors).

**Line 195** — `flash('Resume was not saved. Check the title, field lengths and settings.', 'error')`  
Queue an error message rather than saving invalid information.

**Line 196** — `return render_template('builder.html', resume=resume, data=data), 400`  
Render the last valid or blank editor data with HTTP 400; invalid unsaved edits may need re-entry.

**Line 197** — `with closing(connect()) as db, db:`  
Open a database connection and transaction for the save.

**Line 198** — `if resume_id is None:`  
If the resume does not yet exist, create it.

**Line 199** — `cursor = db.execute('''INSERT INTO resumes`  
Begin a parameterized INSERT command for the resumes table.

**Line 200** — `(title, resume_data, template, color, font_size, user_id)`  
List the six database columns to populate.

**Line 201** — `VALUES (?, ?, ?, ?, ?, ?)''', (*values, session['user_id']))`  
Bind the five values plus the owner ID; *values expands the tuple into separate parameters.

**Line 202** — `resume_id = cursor.lastrowid`  
Retrieve the new record's ID from the insert cursor.

**Line 203** — `else:`  
Otherwise update the existing record.

**Line 204** — `db.execute('''UPDATE resumes SET title=?, resume_data=?, template=?, color=?,`  
Begin the UPDATE command setting title, data, template and colour.

**Line 205** — `font_size=?, updated_at=CURRENT_TIMESTAMP WHERE id=? AND user_id=?''',`  
Set font size and modification timestamp; require matching resume ID and user ID.

**Line 206** — `(*values, resume_id, session['user_id']))`  
Supply the validated values, the resume ID and owner ID as parameters.

**Line 207** — `flash('Resume saved successfully.', 'success')`  
Queue the success message after the transaction completes.

**Line 208** — `return redirect(url_for('edit_resume', resume_id=resume_id))`  
Redirect to the saved editor URL; refreshing the page now does not repeat the POST.

**Line 209** — `return render_template('builder.html', resume=resume, data=data)`  
For GET, render builder.html with its settings and resume data.

**Line 210** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 211** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 212** — `@app.route('/resume/new', methods=['GET', 'POST'])`  
Register the new-resume URL for GET and POST.

**Line 213** — `def new_resume():`  
Define the new-resume handler.

**Line 214** — `if 'user_id' not in session:`  
Check login before creating any resume.

**Line 215** — `template = request.args.get('template', 'classic')`  
Read the desired template from the URL.

**Line 216** — `session['pending_template'] = template if template in TEMPLATES else 'classic'`  
Save the valid template (or classic) in the session for use after login.

**Line 217** — `return redirect(url_for('login'))`  
Redirect the visitor to login.

**Line 218** — `return editor()`  
For authenticated users, call the shared editor without an existing ID.

**Line 219** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 220** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 221** — `@app.route('/resume/<int:resume_id>/edit', methods=['GET', 'POST'])`  
Register an edit URL with an integer resume ID, accepting GET and POST.

**Line 222** — `def edit_resume(resume_id):`  
Define the edit handler with the ID provided by Flask.

**Line 223** — `return editor(resume_id)`  
Call shared editor with this ID.

**Line 224** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 225** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 226** — `@app.route('/resume/<int:resume_id>')`  
Register the read-only preview URL with integer ID.

**Line 227** — `def preview(resume_id):`  
Define the preview handler.

**Line 228** — `if 'user_id' not in session:`  
Check login.

**Line 229** — `return redirect(url_for('login'))`  
Redirect unauthenticated visitors to login.

**Line 230** — `resume = owned_resume(resume_id)`  
Get the owned resume or return 404.

**Line 231** — `return render_template('preview.html', resume=resume, data=json.loads(resume['resume_data']))`  
Render preview.html with settings and decoded resume data.

**Line 232** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 233** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 234** — `@app.post('/resume/<int:resume_id>/delete')`  
Register deletion as POST only; GET cannot delete data.

**Line 235** — `def delete_resume(resume_id):`  
Define deletion handler receiving the integer ID.

**Line 236** — `if 'user_id' not in session:`  
Check the user is logged in.

**Line 237** — `return redirect(url_for('login'))`  
Redirect unauthenticated users to login.

**Line 238** — `owned_resume(resume_id)`  
Verify ownership first.

**Line 239** — `with closing(connect()) as db, db:`  
Open a database transaction for the deletion.

**Line 240** — `db.execute('DELETE FROM resumes WHERE id = ? AND user_id = ?', (resume_id, session['user_id']))`  
Delete only the matching resume and user ID, with parameters.

**Line 241** — `flash('Resume deleted.', 'success')`  
Queue a successful deletion message.

**Line 242** — `return redirect(url_for('dashboard'))`  
Return the browser to dashboard.

**Line 243** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 244** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 245** — `if __name__ == '__main__':`  
Check whether app.py is being executed directly rather than imported by tests.

**Line 246** — `app.run()  # Local development server, debug mode off.`  
Start the Flask development server with its default local address and port.


## database.py

**Line 1** — `"""SQLite setup and connection helpers."""`  
Module docstring describing the database helper file.

**Line 2** — `import sqlite3`  
Import the SQLite library built into Python.

**Line 3** — `from pathlib import Path`  
Import Path for portable file paths on Windows and other systems.

**Line 4** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 5** — `DATABASE = Path(__file__).with_name('database.db')`  
Find the path of database.py and change its filename to database.db; the database stays beside the source code.

**Line 6** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 7** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 8** — `def connect():`  
Define a reusable connection function.

**Line 9** — `db = sqlite3.connect(DATABASE)`  
Open the SQLite database; SQLite creates the file if absent.

**Line 10** — `db.row_factory = sqlite3.Row  # Access columns by name.`  
Set rows to sqlite3.Row objects, so code can access columns by name as well as position.

**Line 11** — `db.execute('PRAGMA foreign_keys = ON')`  
Enable foreign-key constraints for this connection.

**Line 12** — `return db`  
Return the database connection object.

**Line 13** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 14** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 15** — `def init_db():`  
Define the table-initialization helper.

**Line 16** — `db = connect()`  
Open a database connection using our helper.

**Line 17** — `with db:`  
Use a transaction context; it commits on success and rolls back on exception.

**Line 18** — `db.executescript('''`  
Execute the following multi-line SQL script.

**Line 19** — `CREATE TABLE IF NOT EXISTS users (`  
Create the users table if it does not already exist.

**Line 20** — `id INTEGER PRIMARY KEY AUTOINCREMENT,`  
Create an auto-incrementing integer primary key for user IDs.

**Line 21** — `name TEXT NOT NULL,`  
Store a required text name.

**Line 22** — `email TEXT NOT NULL UNIQUE,`  
Store required email text; UNIQUE prevents duplicate emails.

**Line 23** — `password TEXT NOT NULL`  
Store the required password hash as text.

**Line 24** — `);`  
Close the users table definition and finish its SQL statement.

**Line 25** — `CREATE TABLE IF NOT EXISTS resumes (`  
Create the resumes table if it is missing.

**Line 26** — `id INTEGER PRIMARY KEY AUTOINCREMENT,`  
Create a unique auto-incrementing resume ID.

**Line 27** — `user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,`  
Require a valid owner ID referencing users.id; deleting a user cascades to their resumes.

**Line 28** — `title TEXT NOT NULL,`  
Store the required resume title.

**Line 29** — `resume_data TEXT NOT NULL,`  
Store the required JSON text containing resume sections.

**Line 30** — `template TEXT NOT NULL DEFAULT 'classic',`  
Store the template name, with classic as SQL default.

**Line 31** — `color TEXT NOT NULL DEFAULT '#244e91',`  
Store the heading colour, with blue as SQL default.

**Line 32** — `font_size INTEGER NOT NULL DEFAULT 12,`  
Store the integer font size, defaulting to 12 points.

**Line 33** — `created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,`  
Automatically set the record creation time using SQLite's UTC timestamp.

**Line 34** — `updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP`  
Automatically set the initial modification timestamp.

**Line 35** — `);`  
Close the resumes table definition and finish its SQL statement.

**Line 36** — `''')`  
End the multi-line string and executescript call.

**Line 37** — `db.close()`  
Close the database connection to release resources.


## static/js/script.js

**Line 1** — `// Fields in the repeatable form sections. Each entry is an object.`  
Comment for the programmer: Fields in the repeatable form sections. Each entry is an object.. It is not executed.

**Line 2** — `const groups = {`  
Declare a constant object named groups that describes dynamic form sections.

**Line 3** — `education: {school: 'School / college', degree: 'Degree / qualification', year: 'Passing year', grade: 'Percentage / CGPA'},`  
Define education field keys and the corresponding human-readable labels.

**Line 4** — `projects: {name: 'Project name', description: 'Description', technologies: 'Technologies used'},`  
Define project fields, including a description and technologies.

**Line 5** — `experience: {company: 'Company', position: 'Job position', duration: 'Duration', description: 'Description'},`  
Define work experience fields and their labels.

**Line 6** — `certifications: {name: 'Certificate name', issuer: 'Issuing organization'}`  
Define certification fields and their labels.

**Line 7** — `};`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 8** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 9** — `// Fictional information for classroom demonstrations and template previews.`  
Comment for the programmer: Fictional information for classroom demonstrations and template previews.. It is not executed.

**Line 10** — `const sample = {`  
Declare a constant sample object that can fill the form or render a preview.

**Line 11** — `name: 'Aarav Sharma', email: 'aarav@example.com', phone: '+91 00000 00000',`  
Supply fictional name, email and phone.

**Line 12** — `location: 'Jaipur, India', linkedin: 'linkedin.com/in/sample', github: 'github.com/sample',`  
Supply fictional location, LinkedIn and GitHub text.

**Line 13** — `objective: 'BCA student interested in web development and solving practical problems through technology. Looking for opportunities to apply my programming skills.',`  
Supply a sample career objective string.

**Line 14** — `education: [{school: 'Example College', degree: 'Bachelor of Computer Applications', year: '2028', grade: '8.2 CGPA'}],`  
Supply an array containing one education object with four fields.

**Line 15** — `technical: 'Python, HTML, CSS, JavaScript, SQLite', soft: 'Teamwork, Problem solving',`  
Supply comma-separated technical and soft skill strings.

**Line 16** — `projects: [{name: 'Student Expense Tracker', description: 'Built a web application to record and organize daily expenses.', technologies: 'Python, Flask, SQLite'}],`  
Supply a sample projects array with a single project object.

**Line 17** — `experience: [], certifications: [{name: 'Introduction to Python', issuer: 'Example Learning Institute'}],`  
Use an empty experience array and one fictional certification object.

**Line 18** — `languages: 'English, Hindi'`  
Supply a comma-separated language string.

**Line 19** — `};`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 20** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 21** — `// Create elements safely: user content is text, never executable HTML.`  
Comment for the programmer: Create elements safely: user content is text, never executable HTML.. It is not executed.

**Line 22** — `function element(tag, text = '', className = '') {`  
Define a function that creates an HTML element; optional text and class default to empty strings.

**Line 23** — `const node = document.createElement(tag);`  
Use document.createElement to create a DOM node of the requested tag type.

**Line 24** — `node.textContent = text;`  
Set its visible text safely. A string such as <script> is displayed as text, not executed.

**Line 25** — `node.className = className;`  
Set its CSS class name.

**Line 26** — `return node;`  
Return the newly created node to the caller.

**Line 27** — `}`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 28** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 29** — `function addText(parent, tag, value, className = '') {`  
Define a helper to add text to a parent element.

**Line 30** — `if (value) parent.appendChild(element(tag, value, className));`  
If value is not empty, create a node and append it to the parent; empty content is hidden.

**Line 31** — `}`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 32** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 33** — `function section(parent, title) {`  
Define a helper to create a resume section and its heading.

**Line 34** — `const box = element('section', '', 'cv-section');`  
Create a section element with the cv-section class.

**Line 35** — `box.appendChild(element('h2', title));`  
Create an h2 heading and append it to the section.

**Line 36** — `parent.appendChild(box);`  
Append the section to the requested parent.

**Line 37** — `return box;`  
Return the new section so other functions can add content inside it.

**Line 38** — `}`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 39** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 40** — `function textSection(parent, title, value) {`  
Define a helper for sections with a single text value.

**Line 41** — `if (value) addText(section(parent, title), 'p', value);`  
Create the section and paragraph only when the value is nonempty.

**Line 42** — `}`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 43** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 44** — `function joined(values) {`  
Define a function joining an array of contact or metadata strings.

**Line 45** — `return values.filter(Boolean).join(' · ');`  
filter(Boolean) drops empty values, then join separates remaining items with a middle dot.

**Line 46** — `}`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 47** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 48** — `function entries(parent, title, rows, heading, details, extra) {`  
Define a generic renderer for repeated entries such as education or projects.

**Line 49** — `if (!rows || !rows.length) return;`  
Return immediately when the list is absent or empty; no empty heading is displayed.

**Line 50** — `const box = section(parent, title);`  
Create a named section inside the parent.

**Line 51** — `for (const row of rows) {`  
Loop over every object in the rows array.

**Line 52** — `const item = element('div', '', 'cv-entry');`  
Create a wrapper div for the current entry.

**Line 53** — `addText(item, 'h3', row[heading]);`  
Display the value under its heading key as an h3.

**Line 54** — `addText(item, 'p', joined(details.map(key => row[key])), 'cv-meta');`  
map looks up each details key in the row; joined combines the nonempty values into a metadata paragraph.

**Line 55** — `if (extra) addText(item, 'p', row[extra]);`  
If an extra field name is supplied, display its value in another paragraph.

**Line 56** — `box.appendChild(item);`  
Insert the completed entry into the section.

**Line 57** — `}`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 58** — `}`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 59** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 60** — `// All three templates share this renderer. CSS changes the visual layout.`  
Comment for the programmer: All three templates share this renderer. CSS changes the visual layout.. It is not executed.

**Line 61** — `function renderResume(paper, data, settings) {`  
Define the main resume-rendering function; it accepts a DOM element, data object and settings object.

**Line 62** — `paper.className = 'resume-paper ' + settings.template;`  
Assign the shared resume-paper class plus the chosen template class.

**Line 63** — `paper.style.setProperty('--accent', settings.color);`  
Set the CSS custom property --accent to the selected colour.

**Line 64** — `paper.style.setProperty('--cv-size', settings.font_size + 'pt');`  
Set the --cv-size custom property to the chosen font size followed by pt.

**Line 65** — `paper.replaceChildren();`  
Clear old preview children so content is rebuilt rather than duplicated.

**Line 66** — `const header = element('header', '', 'cv-header');`  
Create the resume header element.

**Line 67** — `addText(header, 'h1', data.name || 'Your Name');`  
Add name as h1, or show Your Name when the field is empty.

**Line 68** — `addText(header, 'p', joined([data.email, data.phone, data.location]), 'cv-contact');`  
Join and display the email, phone and location.

**Line 69** — `addText(header, 'p', joined([data.linkedin, data.github]), 'cv-contact');`  
Join and display LinkedIn and GitHub text.

**Line 70** — `paper.appendChild(header);`  
Add the header to the resume paper.

**Line 71** — `const body = element('div', '', 'cv-body');`  
Create a div to contain the resume body.

**Line 72** — `const primary = element('div', '', 'cv-primary');`  
Create a div for main sections.

**Line 73** — `const side = element('div', '', 'cv-side');`  
Create a div for the optional skills sidebar.

**Line 74** — `body.append(primary, side);`  
Insert both columns into the body.

**Line 75** — `paper.appendChild(body);`  
Insert the body into the resume paper.

**Line 76** — `textSection(primary, 'Career Objective', data.objective);`  
Render the objective if present.

**Line 77** — `entries(primary, 'Education', data.education, 'degree', ['school', 'year', 'grade']);`  
Render education entries with degree as heading and school, year and grade as metadata.

**Line 78** — `// The professional design uses a sidebar; the other designs use one column.`  
Comment for the programmer: The professional design uses a sidebar; the other designs use one column.. It is not executed.

**Line 79** — `const skillsParent = settings.template === 'professional' ? side : primary;`  
Ternary expression selects the sidebar only for the professional template; otherwise use the main column.

**Line 80** — `if (data.technical || data.soft) {`  
Check whether technical or soft skills are present.

**Line 81** — `const skills = section(skillsParent, 'Skills');`  
Create the Skills section in the selected parent.

**Line 82** — `addText(skills, 'p', data.technical ? 'Technical: ' + data.technical : '');`  
Show technical skills with their label only when nonempty.

**Line 83** — `addText(skills, 'p', data.soft ? 'Soft: ' + data.soft : '');`  
Show soft skills with their label only when nonempty.

**Line 84** — `}`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 85** — `entries(primary, 'Projects', data.projects, 'name', ['technologies'], 'description');`  
Render each project, showing name, technologies and description.

**Line 86** — `entries(primary, 'Work Experience', data.experience, 'position', ['company', 'duration'], 'description');`  
Render work entries using position, company, duration and description.

**Line 87** — `entries(skillsParent, 'Certifications', data.certifications, 'name', ['issuer']);`  
Render certifications in the appropriate column.

**Line 88** — `textSection(skillsParent, 'Languages', data.languages);`  
Render languages in the appropriate column if present.

**Line 89** — `if (!side.children.length) side.remove();`  
Remove the sidebar if nothing was placed in it.

**Line 90** — `}`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 91** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 92** — `const form = document.getElementById('resume-form');`  
Find the form by its unique HTML ID; on pages without it the result is null.

**Line 93** — `const preview = document.getElementById('resume-preview');`  
Find the preview element by ID; null on pages without a full preview.

**Line 94** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 95** — `function addRow(group, values = {}) {`  
Define a function to add one dynamic row; values defaults to an empty object.

**Line 96** — `const container = document.getElementById(group + '-rows');`  
Find the container for this group by combining its name with -rows.

**Line 97** — `if (container.children.length >= 20) {`  
Check the number of existing rows to enforce the 20-entry limit.

**Line 98** — `alert('You can add up to 20 entries per section.');`  
Show an alert explaining that limit.

**Line 99** — `return;`  
Exit without adding another row.

**Line 100** — `}`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 101** — `const row = element('div', '', 'repeat-row');`  
Create the outer repeat-row div.

**Line 102** — `const fields = element('div', '', 'field-grid');`  
Create a field-grid div to arrange its inputs.

**Line 103** — `for (const key in groups[group]) {`  
Loop through the keys of the group's field-definition object.

**Line 104** — `const label = element('label', groups[group][key]);`  
Create a label using the corresponding readable field label.

**Line 105** — `const input = document.createElement(key === 'description' ? 'textarea' : 'input');`  
Create a textarea for descriptions and a normal input for other fields.

**Line 106** — `input.dataset.key = key;`  
Attach the data-key attribute so readData can identify the field later.

**Line 107** — `input.maxLength = 3000;`  
Restrict text length to 3000 characters in the browser.

**Line 108** — `input.value = values[key] || '';`  
Pre-fill the input with saved/sample data or empty text.

**Line 109** — `label.appendChild(input);`  
Put the input inside its label.

**Line 110** — `fields.appendChild(label);`  
Put the label inside the grid.

**Line 111** — `}`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 112** — `const remove = element('button', 'Remove entry', 'remove-row');`  
Create the Remove entry button and give it a CSS class.

**Line 113** — `remove.type = 'button';`  
Set button type to button so clicking it cannot submit the form.

**Line 114** — `remove.addEventListener('click', function () {`  
Register a click event handler for this particular row.

**Line 115** — `row.remove();`  
Remove that row from the DOM.

**Line 116** — `updatePreview();`  
Rebuild the preview and serialized data after removal.

**Line 117** — `});`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 118** — `row.append(fields, remove);`  
Insert the field grid and remove button into the row.

**Line 119** — `container.appendChild(row);`  
Append the row to the matching section container.

**Line 120** — `}`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 121** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 122** — `// Read the form into a JavaScript object, including every repeatable entry.`  
Comment for the programmer: Read the form into a JavaScript object, including every repeatable entry.. It is not executed.

**Line 123** — `function readData() {`  
Define the function that collects all editable resume values.

**Line 124** — `const data = {};`  
Start an empty JavaScript object.

**Line 125** — `for (const input of form.querySelectorAll('[data-field]')) {`  
Loop over inputs with a data-field attribute using querySelectorAll.

**Line 126** — `data[input.dataset.field] = input.value.trim();`  
Read each input's identifier and trimmed value into the object.

**Line 127** — `}`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 128** — `for (const group in groups) {`  
Loop over every repeatable group.

**Line 129** — `data[group] = [];`  
Start an empty array for the current group.

**Line 130** — `const container = document.getElementById(group + '-rows');`  
Find the DOM container holding its rows.

**Line 131** — `for (const row of container.children) {`  
Loop over each child row in that container.

**Line 132** — `const entry = {};`  
Create an object for this one row.

**Line 133** — `for (const input of row.querySelectorAll('[data-key]')) {`  
Loop over its inputs with data-key attributes.

**Line 134** — `entry[input.dataset.key] = input.value.trim();`  
Store each trimmed value under its corresponding key.

**Line 135** — `}`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 136** — `if (Object.values(entry).some(Boolean)) data[group].push(entry);`  
Object.values returns the row values; some(Boolean) checks for any nonempty value before pushing the object into the array.

**Line 137** — `}`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 138** — `}`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 139** — `return data;`  
Return the object containing all text fields and repeatable arrays.

**Line 140** — `}`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 141** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 142** — `function fillForm(data) {`  
Define the function that fills the form from saved data or sample data.

**Line 143** — `for (const input of form.querySelectorAll('[data-field]')) {`  
Loop over all simple fields.

**Line 144** — `input.value = data[input.dataset.field] || '';`  
Set the input value from the data object, or empty text if missing.

**Line 145** — `}`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 146** — `for (const group in groups) {`  
Loop through the repeatable groups.

**Line 147** — `document.getElementById(group + '-rows').replaceChildren();`  
Remove any previous input rows in the group container.

**Line 148** — `for (const entry of data[group] || []) addRow(group, entry);`  
Loop through saved entries (or an empty array) and rebuild rows with their values.

**Line 149** — `if ((!data[group] || !data[group].length) && (group === 'education' || group === 'projects')) addRow(group);`  
If education or projects have no saved entries, create a blank row to help the user get started.

**Line 150** — `}`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 151** — `updatePreview();`  
Refresh the preview after the form is filled.

**Line 152** — `}`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 153** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 154** — `function updatePreview() {`  
Define a function to update the preview and the hidden data field.

**Line 155** — `const settings = {`  
Begin a settings object.

**Line 156** — `template: document.getElementById('template').value,`  
Read the template dropdown value.

**Line 157** — `color: document.getElementById('color').value,`  
Read the colour picker value.

**Line 158** — `font_size: document.getElementById('font-size').value`  
Read the font-size dropdown value.

**Line 159** — `};`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 160** — `const data = readData();`  
Collect the current data from all fields using readData.

**Line 161** — `renderResume(preview, data, settings);`  
Render the resume with the current data and settings.

**Line 162** — `// Hidden field sends the entire resume in a normal HTML POST request.`  
Comment for the programmer: Hidden field sends the entire resume in a normal HTML POST request.. It is not executed.

**Line 163** — `document.getElementById('resume-data').value = JSON.stringify(data);`  
JSON.stringify converts the object into a JSON string; assign it to the hidden form input for POST submission.

**Line 164** — `}`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 165** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 166** — `if (form) {`  
Run editor-specific logic only if the resume form exists on the page.

**Line 167** — `const initialData = JSON.parse(document.getElementById('initial-data').textContent);`  
Read the JSON embedded by Jinja and parse it into a JavaScript object.

**Line 168** — `fillForm(initialData);`  
Fill the form with that initial data and render a preview.

**Line 169** — `form.addEventListener('input', updatePreview);`  
Listen for input events such as typing so preview updates immediately.

**Line 170** — `form.addEventListener('change', updatePreview);`  
Listen for changes such as selecting a dropdown option.

**Line 171** — `// Use each template's default colour unless the user chose a custom one.`  
Comment for the programmer: Use each template's default colour unless the user chose a custom one.. It is not executed.

**Line 172** — `document.getElementById('template').addEventListener('change', function () {`  
Attach a special change handler to the template dropdown.

**Line 173** — `const color = document.getElementById('color');`  
Locate the colour picker inside the handler.

**Line 174** — `if (color.value === '#202630' || color.value === '#244e91') {`  
Only reset colour if it is one of the two original defaults.

**Line 175** — `color.value = this.value === 'classic' ? '#202630' : '#244e91';`  
Choose black for classic or blue for the other templates using a ternary operator.

**Line 176** — `}`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 177** — `updatePreview();`  
Update the preview after selecting the colour.

**Line 178** — `});`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 179** — `form.addEventListener('submit', updatePreview);`  
Run updatePreview before form submission so the hidden JSON contains the latest data.

**Line 180** — `for (const button of document.querySelectorAll('.add-row')) {`  
Loop over all buttons for adding repeatable rows.

**Line 181** — `button.addEventListener('click', function () { addRow(button.dataset.group); });`  
On click, read the button's data-group value and add a row for that group.

**Line 182** — `}`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 183** — `document.getElementById('sample-button').addEventListener('click', function () {`  
Register a handler for the Load sample data button.

**Line 184** — `if (confirm('Replace the current resume information with fictional sample data?')) fillForm(sample);`  
Ask for confirmation; if accepted, fill the form with the fictional sample object.

**Line 185** — `});`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 186** — `} else if (preview) {`  
If there is no editor but a resume preview exists, this is the saved preview page.

**Line 187** — `const data = JSON.parse(document.getElementById('initial-data').textContent);`  
Parse the saved resume JSON embedded in the HTML.

**Line 188** — `const settings = JSON.parse(document.getElementById('saved-settings').textContent);`  
Parse the saved template, colour and font size settings.

**Line 189** — `renderResume(preview, data, settings);`  
Render the saved resume without an editor.

**Line 190** — `}`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 191** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 192** — `// The same renderer makes homepage and gallery sample thumbnails.`  
Comment for the programmer: The same renderer makes homepage and gallery sample thumbnails.. It is not executed.

**Line 193** — `for (const thumbnail of document.querySelectorAll('[data-sample]')) {`  
Loop through homepage and gallery elements with a data-sample attribute.

**Line 194** — `const paper = element('article');`  
Create a new article element for the thumbnail.

**Line 195** — `renderResume(paper, sample, {template: thumbnail.dataset.sample, color: thumbnail.dataset.sample === 'classic' ? '#202630' : '#244e91', font_size: 12});`  
Render fictional data with the template from its attribute, using default colour and 12pt size.

**Line 196** — `thumbnail.appendChild(paper);`  
Append the sample resume into its thumbnail container.

**Line 197** — `}`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 198** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 199** — `for (const button of document.querySelectorAll('.print-button')) {`  
Loop over all PDF buttons on the current page.

**Line 200** — `button.addEventListener('click', function () { window.print(); });`  
Register a click handler that calls the browser print dialog via window.print().

**Line 201** — `}`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 202** — `for (const target of document.querySelectorAll('[data-confirm]')) {`  
Loop over forms carrying a data-confirm attribute.

**Line 203** — `target.addEventListener('submit', function (event) {`  
Listen for form submission, receiving the event object.

**Line 204** — `if (!confirm(target.dataset.confirm)) event.preventDefault();`  
Show the stored confirmation message; if the user cancels, prevent the default submission.

**Line 205** — `});`  
Close the current code block, object, array or function call as indicated by the punctuation.

**Line 206** — `}`  
Close the current code block, object, array or function call as indicated by the punctuation.


## templates/_template_cards.html

**Line 1** — `<div class="cards three">`  
Creates layout container; CSS class hooks: cards three.

**Line 2** — `{% for name, description in [('classic','Timeless, clean and easy to read.'), ('modern','A bold heading and fresh, modern details.'), ('professional','A structured two-column layout for technical roles.')] %}`  
Loop through the given Python list/tuple to repeat markup.

**Line 3** — `<article class="card template-card">`  
Creates standalone card or resume; CSS class hooks: card template-card.

**Line 4** — `<div class="template-thumb" data-sample="{{ name }}"></div>`  
Mark a thumbnail for the shared JavaScript sample renderer; Insert the Jinja expression value into rendered HTML; Flask escapes ordinary values; Creates layout container; CSS class hooks: template-thumb.

**Line 5** — `<h3>{{ name|capitalize }}</h3><p>{{ description }}</p>`  
Insert the Jinja expression value into rendered HTML; Flask escapes ordinary values; Creates card heading, paragraph.

**Line 6** — `<a class="btn secondary full" href="{{ url_for('new_resume', template=name) }}">Use this template</a>`  
Generate a URL by Flask route or static endpoint name rather than hardcoding it; Creates navigation link; CSS class hooks: btn secondary full.

**Line 7** — `</article>`  
Closes the HTML element(s) shown, ending their nesting.

**Line 8** — `{% endfor %}`  
Close the Jinja loop.

**Line 9** — `</div>`  
Closes the HTML element(s) shown, ending their nesting.


## templates/about.html

**Line 1** — `{% extends 'base.html' %}`  
Inherit the shared base.html layout so navigation, footer and assets do not need to be repeated.

**Line 2** — `{% block title %}About{% endblock %}`  
Set the page-specific browser tab title in the base template.

**Line 3** — `{% block content %}`  
Begin the HTML content that fills base.html’s content block.

**Line 4** — `<section class="wrap section narrow"><p class="eyebrow">ABOUT THE PROJECT</p><h1 class="page-title">A simpler way to build a resume.</h1><p class="lead">ResumeCraft is a BCA third-semester minor project designed for students and freshers.</p><article class="card"><h2>Why ResumeCraft?</h2><p>Formatting a resume manually can take time. ResumeCraft separates the information from its design, so you can focus on your qualifications and experience.</p><h2>How it works</h2><p>Create an account, choose a template, enter your details, save your resume and use your browser to export it as a PDF.</p><h2>Built with</h2><p>HTML, CSS, JavaScript, Python, Flask, Jinja2 and SQLite. No paid APIs or external services.</p><a class="btn" href="{{ url_for('new_resume') }}">Create a resume</a></article></section>`  
Generate a URL by Flask route or static endpoint name rather than hardcoding it; Creates content section, paragraph, main heading, standalone card or resume, section heading, navigation link; CSS class hooks: wrap section narrow, eyebrow, page-title, lead, card, btn.

**Line 5** — `{% endblock %}`  
End the current Jinja block.


## templates/base.html

**Line 1** — `<!DOCTYPE html>`  
Tell the browser this is an HTML5 document.

**Line 2** — `<html lang="en">`  
Creates document root.

**Line 3** — `<head>`  
Creates document metadata.

**Line 4** — `<meta charset="UTF-8">`  
Use UTF-8 encoding for letters and symbols; Creates meta element.

**Line 5** — `<meta name="viewport" content="width=device-width, initial-scale=1.0">`  
Set the viewport to the device width for responsive layouts; Creates meta element.

**Line 6** — `<title>{% block title %}ResumeCraft{% endblock %} | Online Resume Builder</title>`  
Define the browser tab title and Jinja title block; Creates title element.

**Line 7** — `<link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">`  
Load the external CSS stylesheet through Flask’s static URL; Generate a URL by Flask route or static endpoint name rather than hardcoding it; Creates link element.

**Line 8** — `<link rel="stylesheet" href="{{ url_for('static', filename='css/resume.css') }}">`  
Load the external CSS stylesheet through Flask’s static URL; Generate a URL by Flask route or static endpoint name rather than hardcoding it; Creates link element.

**Line 9** — `<script src="{{ url_for('static', filename='js/script.js') }}" defer></script>`  
Load shared JavaScript; defer runs it after HTML parsing; Generate a URL by Flask route or static endpoint name rather than hardcoding it; Creates script element.

**Line 10** — `</head>`  
Closes the HTML element(s) shown, ending their nesting.

**Line 11** — `<body>`  
Creates visible page body.

**Line 12** — `<header class="site-header">`  
Creates site header; CSS class hooks: site-header.

**Line 13** — `<nav class="nav wrap" aria-label="Main navigation">`  
Creates navigation area; CSS class hooks: nav wrap.

**Line 14** — `<a class="brand" href="{{ url_for('home') }}"><span class="brand-mark">R</span> ResumeCraft<span class="brand-dot">.</span></a>`  
Generate a URL by Flask route or static endpoint name rather than hardcoding it; Creates navigation link, inline text; CSS class hooks: brand, brand-mark, brand-dot.

**Line 15** — `<div class="nav-links">`  
Creates layout container; CSS class hooks: nav-links.

**Line 16** — `<a href="{{ url_for('home') }}">Home</a>`  
Generate a URL by Flask route or static endpoint name rather than hardcoding it; Creates navigation link.

**Line 17** — `<a href="{{ url_for('gallery') }}">Templates</a>`  
Generate a URL by Flask route or static endpoint name rather than hardcoding it; Creates navigation link.

**Line 18** — `<a href="{{ url_for('about') }}">About</a>`  
Generate a URL by Flask route or static endpoint name rather than hardcoding it; Creates navigation link.

**Line 19** — `{% if session.get('user_id') %}`  
Jinja conditionally renders markup based on the expression shown.

**Line 20** — `<a href="{{ url_for('dashboard') }}">Dashboard</a>`  
Generate a URL by Flask route or static endpoint name rather than hardcoding it; Creates navigation link.

**Line 21** — `<form method="post" action="{{ url_for('logout') }}">`  
Generate a URL by Flask route or static endpoint name rather than hardcoding it; Send submitted form fields using HTTP POST; Creates input submission form.

**Line 22** — `<input type="hidden" name="csrf_token" value="{{ csrf_token }}">`  
Include the hidden session-matching CSRF token in the POST form; Insert the Jinja expression value into rendered HTML; Flask escapes ordinary values; Creates input control.

**Line 23** — `<button class="btn small secondary">Log out</button>`  
Creates clickable action; CSS class hooks: btn small secondary.

**Line 24** — `</form>`  
Closes the HTML element(s) shown, ending their nesting.

**Line 25** — `{% else %}`  
Jinja renders the alternate branch if the earlier condition was false.

**Line 26** — `<a href="{{ url_for('login') }}">Log in</a>`  
Generate a URL by Flask route or static endpoint name rather than hardcoding it; Creates navigation link.

**Line 27** — `<a class="btn small" href="{{ url_for('register') }}">Get started</a>`  
Generate a URL by Flask route or static endpoint name rather than hardcoding it; Creates navigation link; CSS class hooks: btn small.

**Line 28** — `{% endif %}`  
Close a Jinja conditional.

**Line 29** — `</div>`  
Closes the HTML element(s) shown, ending their nesting.

**Line 30** — `</nav>`  
Closes the HTML element(s) shown, ending their nesting.

**Line 31** — `</header>`  
Closes the HTML element(s) shown, ending their nesting.

**Line 32** — `{% with messages = get_flashed_messages(with_categories=true) %}`  
Create a temporary Jinja variable, here for flashed messages.

**Line 33** — `{% if messages %}<div class="wrap notices" aria-live="polite">`  
Jinja conditionally renders markup based on the expression shown; Creates layout container; CSS class hooks: wrap notices.

**Line 34** — `{% for category, message in messages %}<p class="notice {{ category }}">{{ message }}</p>{% endfor %}`  
Loop through the given Python list/tuple to repeat markup; Close the Jinja loop; Insert the Jinja expression value into rendered HTML; Flask escapes ordinary values; Creates paragraph.

**Line 35** — `</div>{% endif %}`  
Close a Jinja conditional; Closes the HTML element(s) shown, ending their nesting.

**Line 36** — `{% endwith %}`  
End the temporary variable block.

**Line 37** — `<main>{% block content %}{% endblock %}</main>`  
Creates main content.

**Line 38** — `<footer class="site-footer"><div class="wrap footer-inner"><strong>ResumeCraft.</strong><span>Build your next opportunity.</span><span>BCA minor project · 2026</span></div></footer>`  
Creates page footer, layout container, emphasized text, inline text; CSS class hooks: site-footer, wrap footer-inner.

**Line 39** — `</body>`  
Closes the HTML element(s) shown, ending their nesting.

**Line 40** — `</html>`  
Closes the HTML element(s) shown, ending their nesting.


## templates/builder.html

**Line 1** — `{% extends 'base.html' %}`  
Inherit the shared base.html layout so navigation, footer and assets do not need to be repeated.

**Line 2** — `{% block title %}Resume editor{% endblock %}`  
Set the page-specific browser tab title in the base template.

**Line 3** — `{% block content %}`  
Begin the HTML content that fills base.html’s content block.

**Line 4** — `<div class="editor-shell">`  
Open the outer editor layout container.

**Line 5** — `<div class="editor-heading"><div><a class="text-link" href="{{ url_for('dashboard') }}">← Dashboard</a><h1 class="page-title">Resume editor</h1></div><div class="actions"><button type="button" class="btn secondary" id="sample-button">Load sample data</button><button type="button" class="btn secondary print-button">Download PDF</button><button type="submit" form="resume-form" class="btn">Save resume</button></div></div>`  
Build the toolbar: dashboard link, heading, sample button (JS ID), PDF button (print-button class) and submit button associated with resume-form by its form attribute.

**Line 6** — `<div class="editor-grid">`  
Start the two-column editor grid.

**Line 7** — `<form id="resume-form" method="post" class="editor-form">`  
Open the form with POST method; its ID connects it to JavaScript and the external save button.

**Line 8** — `<input type="hidden" name="csrf_token" value="{{ csrf_token }}">`  
Hidden CSRF token comes from Flask's context processor and is submitted with the form.

**Line 9** — `<input type="hidden" name="resume_data" id="resume-data">`  
Hidden resume_data input is filled with JSON by updatePreview() and read by Flask.

**Line 10** — `<section class="card form-section"><h2>Resume settings</h2>`  
Open the settings card with a heading.

**Line 11** — `<label>Resume title<input name="title" maxlength="100" required value="{{ resume['title'] }}"></label>`  
Title field posts as title, must be nonempty and has a 100-character limit; Jinja fills saved title.

**Line 12** — `<div class="field-grid"><label>Template<select name="template" id="template">{% for item in ['classic','modern','professional'] %}<option value="{{ item }}" {% if resume['template'] == item %}selected{% endif %}>{{ item|capitalize }}</option>{% endfor %}</select></label>`  
Start field grid, create a template dropdown, loop through three choices and mark the current saved template selected.

**Line 13** — `<label>Heading colour<input type="color" name="color" id="color" value="{{ resume['color'] }}"></label>`  
Create a native colour picker named color with the saved value.

**Line 14** — `<label>Font size (pt)<select name="font_size" id="font-size">{% for n in range(10, 15) %}<option value="{{ n }}" {% if resume['font_size'] == n %}selected{% endif %}>{{ n }}</option>{% endfor %}</select></label></div>`  
Create font-size select; Jinja loops 10–14, selects saved size and closes the field grid.

**Line 15** — `</section>`  
Close the settings section.

**Line 16** — `<section class="card form-section"><h2>01 · Personal information</h2><div class="field-grid">`  
Open personal information card and field grid.

**Line 17** — `{% for key, label in [('name','Full name'),('email','Email'),('phone','Phone'),('location','Location'),('linkedin','LinkedIn profile'),('github','GitHub profile')] %}<label>{{ label }}<input data-field="{{ key }}" maxlength="3000" {% if key == 'email' %}type="email"{% endif %}></label>{% endfor %}`  
Jinja loops through keys and labels to build six inputs; data-field identifies each for JS, email gets type=email for browser validation.

**Line 18** — `</div></section>`  
Close the field grid and personal card.

**Line 19** — `<section class="card form-section"><h2>02 · Career objective</h2><label>Introduce yourself<textarea data-field="objective" rows="4" maxlength="3000" placeholder="Write a short career objective..."></textarea></label></section>`  
Create the objective textarea with rows, length limit and a helpful placeholder. data-field is read by JS.

**Line 20** — `<section class="card form-section"><h2>03 · Education</h2><div id="education-rows"></div><button type="button" class="btn small secondary add-row" data-group="education">+ Add education</button></section>`  
Create the education container and add-row button; data-group tells addRow which field definitions to use.

**Line 21** — `<section class="card form-section"><h2>04 · Skills</h2><label>Technical skills<textarea data-field="technical" rows="2" maxlength="3000" placeholder="Python, HTML, SQL"></textarea></label><label>Soft skills<textarea data-field="soft" rows="2" maxlength="3000" placeholder="Teamwork, Communication"></textarea></label><small>Separate skills with commas.</small></section>`  
Create technical and soft skill textareas and instructions to separate values with commas.

**Line 22** — `<section class="card form-section"><h2>05 · Projects</h2><div id="projects-rows"></div><button type="button" class="btn small secondary add-row" data-group="projects">+ Add project</button></section>`  
Create the projects rows container and button that calls addRow for projects.

**Line 23** — `<section class="card form-section"><h2>06 · Work experience <small>Optional</small></h2><div id="experience-rows"></div><button type="button" class="btn small secondary add-row" data-group="experience">+ Add experience</button></section>`  
Create optional work experience rows container and add button.

**Line 24** — `<section class="card form-section"><h2>07 · Certifications</h2><div id="certifications-rows"></div><button type="button" class="btn small secondary add-row" data-group="certifications">+ Add certification</button></section>`  
Create certification rows container and add button.

**Line 25** — `<section class="card form-section"><h2>08 · Languages</h2><label>Languages known<input data-field="languages" maxlength="3000" placeholder="English, Hindi"></label></section>`  
Create the languages input and placeholder.

**Line 26** — `<button class="btn full">Save resume</button>`  
Submit the form to Flask using a second save button at the bottom.

**Line 27** — `<noscript><p>Enable JavaScript to edit and save your resume.</p></noscript>`  
Show a message if JavaScript is disabled.

**Line 28** — `</form>`  
Close the form.

**Line 29** — `<aside class="preview-panel"><div class="preview-label">LIVE PREVIEW <span>A4 layout</span></div><div class="paper-frame"><article id="resume-preview" class="resume-paper"></article></div><p class="muted preview-note">PDF export uses your browser’s Save as PDF option.</p></aside>`  
Create the right-hand preview panel and article with ID resume-preview; JS fills it, and the note explains PDF printing.

**Line 30** — `</div>`  
Close editor grid.

**Line 31** — `</div>`  
Close editor shell.

**Line 32** — `<script type="application/json" id="initial-data">{{ data|tojson }}</script>`  
Embed the Python data dictionary as safe JSON using Jinja's tojson filter; type application/json prevents it from running as JavaScript.

**Line 33** — `{% endblock %}`  
End the current Jinja block.


## templates/dashboard.html

**Line 1** — `{% extends 'base.html' %}`  
Inherit the shared base.html layout so navigation, footer and assets do not need to be repeated.

**Line 2** — `{% block title %}Dashboard{% endblock %}`  
Set the page-specific browser tab title in the base template.

**Line 3** — `{% block content %}`  
Begin the HTML content that fills base.html’s content block.

**Line 4** — `<section class="wrap section">`  
Creates content section; CSS class hooks: wrap section.

**Line 5** — `<div class="section-heading"><div><p class="eyebrow">YOUR WORKSPACE</p><h1 class="page-title">Welcome, {{ session['name'] }}.</h1><p class="muted">Create and manage your resumes.</p></div><a class="btn" href="{{ url_for('new_resume') }}">+ Create new resume</a></div>`  
Generate a URL by Flask route or static endpoint name rather than hardcoding it; Creates layout container, paragraph, main heading, navigation link; CSS class hooks: section-heading, eyebrow, page-title, muted, btn.

**Line 6** — `<div class="section-heading"><h2>My resumes <span class="count">{{ resumes|length }}</span></h2></div>`  
Insert the Jinja expression value into rendered HTML; Flask escapes ordinary values; Creates layout container, section heading, inline text; CSS class hooks: section-heading, count.

**Line 7** — `{% if resumes %}<div class="cards three">`  
Jinja conditionally renders markup based on the expression shown; Creates layout container; CSS class hooks: cards three.

**Line 8** — `{% for resume in resumes %}<article class="card saved-card">`  
Loop through the given Python list/tuple to repeat markup; Creates standalone card or resume; CSS class hooks: card saved-card.

**Line 9** — `<div class="file-icon" aria-hidden="true">▤</div><p class="eyebrow">{{ resume['template'] }} template</p><h3>{{ resume['title'] }}</h3><p class="muted">Updated {{ resume['updated_at'] }} UTC</p>`  
Insert the Jinja expression value into rendered HTML; Flask escapes ordinary values; Creates layout container, paragraph, card heading; CSS class hooks: file-icon, eyebrow, muted.

**Line 10** — `<div class="actions"><a class="btn small" href="{{ url_for('edit_resume', resume_id=resume['id']) }}">Edit</a><a class="btn small secondary" href="{{ url_for('preview', resume_id=resume['id']) }}">View</a>`  
Generate a URL by Flask route or static endpoint name rather than hardcoding it; Creates layout container, navigation link; CSS class hooks: actions, btn small, btn small secondary.

**Line 11** — `<form method="post" action="{{ url_for('delete_resume', resume_id=resume['id']) }}" data-confirm="Delete this resume permanently?"><input type="hidden" name="csrf_token" value="{{ csrf_token }}"><button class="btn small danger">Delete</button></form></div>`  
Generate a URL by Flask route or static endpoint name rather than hardcoding it; Include the hidden session-matching CSRF token in the POST form; Send submitted form fields using HTTP POST; Store the message JS displays before form submission; Creates input submission form, input control, clickable action; CSS class hooks: btn small danger.

**Line 12** — `</article>{% endfor %}`  
Close the Jinja loop; Closes the HTML element(s) shown, ending their nesting.

**Line 13** — `</div>{% else %}<article class="card empty"><div class="file-icon">▤</div><h2>No resumes yet</h2><p>Make your first resume and it will appear here.</p><a class="btn" href="{{ url_for('new_resume') }}">Create my first resume</a></article>{% endif %}`  
Jinja renders the alternate branch if the earlier condition was false; Close a Jinja conditional; Generate a URL by Flask route or static endpoint name rather than hardcoding it; Creates standalone card or resume, layout container, section heading, paragraph, navigation link; CSS class hooks: card empty, file-icon, btn.

**Line 14** — `</section>`  
Closes the HTML element(s) shown, ending their nesting.

**Line 15** — `{% endblock %}`  
End the current Jinja block.


## templates/gallery.html

**Line 1** — `{% extends 'base.html' %}`  
Inherit the shared base.html layout so navigation, footer and assets do not need to be repeated.

**Line 2** — `{% block title %}Templates{% endblock %}`  
Set the page-specific browser tab title in the base template.

**Line 3** — `{% block content %}`  
Begin the HTML content that fills base.html’s content block.

**Line 4** — `<section class="wrap section"><p class="eyebrow">TEMPLATE GALLERY</p><h1 class="page-title">Find your resume style.</h1><p class="lead">Choose a starting design. Change it anytime without losing your details.</p>{% include '_template_cards.html' %}</section>`  
Include the shared template-card fragment; Creates content section, paragraph, main heading; CSS class hooks: wrap section, eyebrow, page-title, lead.

**Line 5** — `{% endblock %}`  
End the current Jinja block.


## templates/index.html

**Line 1** — `{% extends 'base.html' %}`  
Inherit the shared base.html layout so navigation, footer and assets do not need to be repeated.

**Line 2** — `{% block title %}Home{% endblock %}`  
Set the page-specific browser tab title in the base template.

**Line 3** — `{% block content %}`  
Begin the HTML content that fills base.html’s content block.

**Line 4** — `<section class="hero wrap">`  
Creates content section; CSS class hooks: hero wrap.

**Line 5** — `<div>`  
Creates layout container.

**Line 6** — `<p class="eyebrow">YOUR CAREER STARTS HERE</p>`  
Creates paragraph; CSS class hooks: eyebrow.

**Line 7** — `<h1>Create your professional resume in minutes<span class="brand-dot">.</span></h1>`  
Creates main heading, inline text; CSS class hooks: brand-dot.

**Line 8** — `<p class="lead">Turn your skills, education and projects into a polished resume. No design experience needed.</p>`  
Creates paragraph; CSS class hooks: lead.

**Line 9** — `<div class="actions"><a class="btn" href="{{ url_for('new_resume') }}">Create my resume →</a><a class="btn secondary" href="{{ url_for('gallery') }}">Explore templates</a></div>`  
Generate a URL by Flask route or static endpoint name rather than hardcoding it; Creates layout container, navigation link; CSS class hooks: actions, btn, btn secondary.

**Line 10** — `<p class="muted hero-note">Free to use · No paid services · Easy PDF export</p>`  
Creates paragraph; CSS class hooks: muted hero-note.

**Line 11** — `</div>`  
Closes the HTML element(s) shown, ending their nesting.

**Line 12** — `<div class="hero-art"><div class="preview-label">RESUME PREVIEW <span>● Ready to customize</span></div><div class="sample-paper" data-sample="modern"></div></div>`  
Mark a thumbnail for the shared JavaScript sample renderer; Creates layout container, inline text; CSS class hooks: hero-art, preview-label, sample-paper.

**Line 13** — `</section>`  
Closes the HTML element(s) shown, ending their nesting.

**Line 14** — `<section class="wrap section">`  
Creates content section; CSS class hooks: wrap section.

**Line 15** — `<p class="eyebrow">SIMPLE BY DESIGN</p><h2>Everything you need to get started.</h2>`  
Creates paragraph, section heading; CSS class hooks: eyebrow.

**Line 16** — `<div class="cards three">`  
Creates layout container; CSS class hooks: cards three.

**Line 17** — `<article class="card"><span class="feature-number">01</span><h3>Fill in your details</h3><p>Add your education, skills and projects using an easy form.</p></article>`  
Creates standalone card or resume, inline text, card heading, paragraph; CSS class hooks: card, feature-number.

**Line 18** — `<article class="card"><span class="feature-number">02</span><h3>Make it yours</h3><p>Pick a template, adjust the colour and see your resume update live.</p></article>`  
Creates standalone card or resume, inline text, card heading, paragraph; CSS class hooks: card, feature-number.

**Line 19** — `<article class="card"><span class="feature-number">03</span><h3>Save and share</h3><p>Keep your resumes in your account and export a PDF when ready.</p></article>`  
Creates standalone card or resume, inline text, card heading, paragraph; CSS class hooks: card, feature-number.

**Line 20** — `</div>`  
Closes the HTML element(s) shown, ending their nesting.

**Line 21** — `</section>`  
Closes the HTML element(s) shown, ending their nesting.

**Line 22** — `<section class="wrap section"><div class="section-heading"><div><p class="eyebrow">FIND YOUR STYLE</p><h2>Three designs. Your story.</h2></div><a href="{{ url_for('gallery') }}" class="text-link">View all templates →</a></div>`  
Generate a URL by Flask route or static endpoint name rather than hardcoding it; Creates content section, layout container, paragraph, section heading, navigation link; CSS class hooks: wrap section, section-heading, eyebrow, text-link.

**Line 23** — `{% include '_template_cards.html' %}`  
Include the shared template-card fragment.

**Line 24** — `</section>`  
Closes the HTML element(s) shown, ending their nesting.

**Line 25** — `{% endblock %}`  
End the current Jinja block.


## templates/login.html

**Line 1** — `{% extends 'base.html' %}`  
Inherit the shared base.html layout so navigation, footer and assets do not need to be repeated.

**Line 2** — `{% block title %}Log in{% endblock %}`  
Set the page-specific browser tab title in the base template.

**Line 3** — `{% block content %}`  
Begin the HTML content that fills base.html’s content block.

**Line 4** — `<section class="auth-area"><div class="card auth-card"><p class="eyebrow">WELCOME BACK</p><h1 class="page-title">Log in</h1><p class="muted">Access your saved resumes.</p>`  
Creates content section, layout container, paragraph, main heading; CSS class hooks: auth-area, card auth-card, eyebrow, page-title, muted.

**Line 5** — `<form method="post" class="stack">`  
Send submitted form fields using HTTP POST; Creates input submission form; CSS class hooks: stack.

**Line 6** — `<input type="hidden" name="csrf_token" value="{{ csrf_token }}">`  
Include the hidden session-matching CSRF token in the POST form; Insert the Jinja expression value into rendered HTML; Flask escapes ordinary values; Creates input control.

**Line 7** — `<label>Email<input name="email" type="email" autocomplete="email" maxlength="254" required value="{{ request.form.get('email', '') }}"></label>`  
Require the input before the browser submits; Limit input length in the browser; Tell the browser which kind of autofill is appropriate; Insert the Jinja expression value into rendered HTML; Flask escapes ordinary values; Creates field label, input control.

**Line 8** — `<label>Password<input name="password" type="password" autocomplete="current-password" maxlength="128" required></label>`  
Require the input before the browser submits; Limit input length in the browser; Tell the browser which kind of autofill is appropriate; Creates field label, input control.

**Line 9** — `<button class="btn full">Log in</button>`  
Creates clickable action; CSS class hooks: btn full.

**Line 10** — `</form><p class="muted">New here? <a class="text-link" href="{{ url_for('register') }}">Create an account</a></p></div></section>`  
Generate a URL by Flask route or static endpoint name rather than hardcoding it; Creates paragraph, navigation link; CSS class hooks: muted, text-link.

**Line 11** — `{% endblock %}`  
End the current Jinja block.


## templates/preview.html

**Line 1** — `{% extends 'base.html' %}`  
Inherit the shared base.html layout so navigation, footer and assets do not need to be repeated.

**Line 2** — `{% block title %}Preview{% endblock %}`  
Set the page-specific browser tab title in the base template.

**Line 3** — `{% block content %}`  
Begin the HTML content that fills base.html’s content block.

**Line 4** — `<section class="wrap section preview-page"><div class="section-heading"><div><a class="text-link" href="{{ url_for('dashboard') }}">← Dashboard</a><h1 class="page-title">{{ resume['title'] }}</h1></div><div class="actions"><a class="btn secondary" href="{{ url_for('edit_resume', resume_id=resume['id']) }}">Edit resume</a><button class="btn print-button" type="button">Download PDF</button></div></div><div class="paper-frame"><article id="resume-preview" class="resume-paper"></article></div><p class="muted preview-note">Choose Save as PDF in your browser's print dialog.</p></section>`  
Generate a URL by Flask route or static endpoint name rather than hardcoding it; Mark a button that calls window.print(); Creates content section, layout container, navigation link, main heading, clickable action, standalone card or resume, paragraph; CSS class hooks: wrap section preview-page, section-heading, text-link, page-title, actions, btn secondary, btn print-button, paper-frame, resume-paper, muted preview-note.

**Line 5** — `<script type="application/json" id="initial-data">{{ data|tojson }}</script>`  
Embed server data as non-executable JSON for JavaScript to parse; Insert the Jinja expression value into rendered HTML; Flask escapes ordinary values; Creates script element.

**Line 6** — `<script type="application/json" id="saved-settings">{{ {'template': resume['template'], 'color': resume['color'], 'font_size': resume['font_size']}|tojson }}</script>`  
Embed server data as non-executable JSON for JavaScript to parse; Insert the Jinja expression value into rendered HTML; Flask escapes ordinary values; Creates script element.

**Line 7** — `{% endblock %}`  
End the current Jinja block.


## templates/register.html

**Line 1** — `{% extends 'base.html' %}`  
Inherit the shared base.html layout so navigation, footer and assets do not need to be repeated.

**Line 2** — `{% block title %}Register{% endblock %}`  
Set the page-specific browser tab title in the base template.

**Line 3** — `{% block content %}`  
Begin the HTML content that fills base.html’s content block.

**Line 4** — `<section class="auth-area"><div class="card auth-card"><p class="eyebrow">GET STARTED</p><h1 class="page-title">Create an account</h1><p class="muted">Keep your resumes in one place.</p>`  
Creates content section, layout container, paragraph, main heading; CSS class hooks: auth-area, card auth-card, eyebrow, page-title, muted.

**Line 5** — `<form method="post" class="stack">`  
Send submitted form fields using HTTP POST; Creates input submission form; CSS class hooks: stack.

**Line 6** — `<input type="hidden" name="csrf_token" value="{{ csrf_token }}">`  
Include the hidden session-matching CSRF token in the POST form; Insert the Jinja expression value into rendered HTML; Flask escapes ordinary values; Creates input control.

**Line 7** — `<label>Full name<input name="name" autocomplete="name" maxlength="100" required value="{{ request.form.get('name', '') }}"></label>`  
Require the input before the browser submits; Limit input length in the browser; Tell the browser which kind of autofill is appropriate; Insert the Jinja expression value into rendered HTML; Flask escapes ordinary values; Creates field label, input control.

**Line 8** — `<label>Email<input name="email" type="email" autocomplete="email" maxlength="254" required value="{{ request.form.get('email', '') }}"></label>`  
Require the input before the browser submits; Limit input length in the browser; Tell the browser which kind of autofill is appropriate; Insert the Jinja expression value into rendered HTML; Flask escapes ordinary values; Creates field label, input control.

**Line 9** — `<label>Password<input name="password" type="password" minlength="8" maxlength="128" autocomplete="new-password" required><small>At least 8 characters.</small></label>`  
Require the input before the browser submits; Limit input length in the browser; Tell the browser which kind of autofill is appropriate; Creates field label, input control, small explanatory text.

**Line 10** — `<label>Confirm password<input name="confirm" type="password" minlength="8" maxlength="128" autocomplete="new-password" required></label>`  
Require the input before the browser submits; Limit input length in the browser; Tell the browser which kind of autofill is appropriate; Creates field label, input control.

**Line 11** — `<button class="btn full">Create account</button>`  
Creates clickable action; CSS class hooks: btn full.

**Line 12** — `</form><p class="muted">Already registered? <a class="text-link" href="{{ url_for('login') }}">Log in</a></p></div></section>`  
Generate a URL by Flask route or static endpoint name rather than hardcoding it; Creates paragraph, navigation link; CSS class hooks: muted, text-link.

**Line 13** — `{% endblock %}`  
End the current Jinja block.


## static/css/style.css

**Line 1** — `/* Common colours and reusable page components. */`  
Common colours and reusable page components. (comment; not a CSS rule).

**Line 2** — `:root {`  
Select :root and start the style block.

**Line 3** — `--ink: #17243b;`  
Inside the current CSS rule, --ink: #17243b — defines a reusable CSS custom property.

**Line 4** — `--muted: #58667a;`  
Inside the current CSS rule, --muted: #58667a — defines a reusable CSS custom property.

**Line 5** — `--primary: #3159c6;`  
Inside the current CSS rule, --primary: #3159c6 — defines a reusable CSS custom property.

**Line 6** — `--border: #dce3ee;`  
Inside the current CSS rule, --border: #dce3ee — defines a reusable CSS custom property.

**Line 7** — `--background: #f5f7fb;`  
Inside the current CSS rule, --background: #f5f7fb — defines a reusable CSS custom property.

**Line 8** — `--white: #fff;`  
Inside the current CSS rule, --white: #fff — defines a reusable CSS custom property.

**Line 9** — `}`  
Close the current rule or conditional block.

**Line 10** — `* { box-sizing: border-box; }`  
Select *; box-sizing: border-box — controls whether padding and border count inside the declared width.

**Line 11** — `body { margin: 0; font: 16px/1.55 system-ui, 'Segoe UI', sans-serif; color: var(--ink); background: var(--background); }`  
Select body; margin: 0 — sets space outside the element (auto can center it); font: 16px/1.55 system-ui, 'Segoe UI', sans-serif — sets font size, line height and typeface together; color: var(--ink) — sets text colour; background: var(--background) — sets the fill/background.

**Line 12** — `a { color: inherit; text-decoration: none; }`  
Select a; color: inherit — sets text colour; text-decoration: none — adds or removes text underline.

**Line 13** — `button, input, textarea, select { font: inherit; }`  
Select button, input, textarea, select; font: inherit — sets font size, line height and typeface together.

**Line 14** — `button { cursor: pointer; }`  
Select button; cursor: pointer — sets pointer appearance.

**Line 15** — `h1, h2, h3, p { margin: 0 0 12px; }`  
Select h1, h2, h3, p; margin: 0 0 12px — sets space outside the element (auto can center it).

**Line 16** — `h1, h2, h3 { line-height: 1.2; }`  
Select h1, h2, h3; line-height: 1.2 — sets height of each text line.

**Line 17** — `h2 { font-size: 26px; }`  
Select h2; font-size: 26px — sets text size.

**Line 18** — `h3 { font-size: 19px; }`  
Select h3; font-size: 19px — sets text size.

**Line 19** — `.wrap { max-width: 1180px; width: calc(100% - 64px); margin: auto; }`  
Select .wrap; max-width: 1180px — limits the width; width: calc(100% - 64px) — sets the element width; margin: auto — sets space outside the element (auto can center it).

**Line 20** — `.site-header { background: white; border-bottom: 1px solid var(--border); }`  
Select .site-header; background: white — sets the fill/background; border-bottom: 1px solid var(--border) — sets the bottom border.

**Line 21** — `.nav, .nav-links, .actions, .section-heading, .footer-inner { display: flex; align-items: center; gap: 14px; }`  
Select .nav, .nav-links, .actions, .section-heading, .footer-inner; display: flex — chooses the layout mode (flex, grid, block, inline or none); align-items: center — aligns children across the flex/grid axis; gap: 14px — sets space between flex/grid children.

**Line 22** — `.nav { min-height: 74px; justify-content: space-between; }`  
Select .nav; min-height: 74px — sets the minimum height; justify-content: space-between — distributes children along the layout axis.

**Line 23** — `.brand { display: flex; align-items: center; gap: 7px; font-size: 23px; font-weight: 800; letter-spacing: -1px; white-space: nowrap; }`  
Select .brand; display: flex — chooses the layout mode (flex, grid, block, inline or none); align-items: center — aligns children across the flex/grid axis; gap: 7px — sets space between flex/grid children; font-size: 23px — sets text size; font-weight: 800 — sets text thickness; letter-spacing: -1px — adjusts space between letters; white-space: nowrap — controls wrapping and line-break handling.

**Line 24** — `.brand-mark { background: var(--primary); color: white; border-radius: 9px; width: 34px; height: 34px; display: grid; place-items: center; font-size: 21px; }`  
Select .brand-mark; background: var(--primary) — sets the fill/background; color: white — sets text colour; border-radius: 9px — rounds corners; width: 34px — sets the element width; height: 34px — sets height; display: grid — chooses the layout mode (flex, grid, block, inline or none); place-items: center — centers/aligns children along both axes; font-size: 21px — sets text size.

**Line 25** — `.brand-dot, .text-link { color: var(--primary); }`  
Select .brand-dot, .text-link; color: var(--primary) — sets text colour.

**Line 26** — `.nav-links { gap: 22px; flex-wrap: wrap; font-size: 14px; font-weight: 600; }`  
Select .nav-links; gap: 22px — sets space between flex/grid children; flex-wrap: wrap — lets flex children wrap onto a new row; font-size: 14px — sets text size; font-weight: 600 — sets text thickness.

**Line 27** — `.nav-links a:hover, .text-link:hover { text-decoration: underline; }`  
Select .nav-links a:hover, .text-link:hover; text-decoration: underline — adds or removes text underline.

**Line 28** — `.btn { display: inline-flex; align-items: center; justify-content: center; border: 1px solid var(--primary); border-radius: 8px; background: var(--primary); color: white; padding: 11px 17px; font-weight: 650; line-height: 1.4; text-align: center; transition: background .15s; }`  
Select .btn; display: inline-flex — chooses the layout mode (flex, grid, block, inline or none); align-items: center — aligns children across the flex/grid axis; justify-content: center — distributes children along the layout axis; border: 1px solid var(--primary) — sets the border thickness, style and colour; border-radius: 8px — rounds corners; background: var(--primary) — sets the fill/background; color: white — sets text colour; padding: 11px 17px — sets space inside the element; font-weight: 650 — sets text thickness; line-height: 1.4 — sets height of each text line; text-align: center — aligns text horizontally; transition: background .15s — smooths changes to a property.

**Line 29** — `.btn:hover { background: #24449e; color: white; }`  
Select .btn:hover; background: #24449e — sets the fill/background; color: white — sets text colour.

**Line 30** — `.btn.secondary { background: white; color: var(--primary); border-color: var(--border); }`  
Select .btn.secondary; background: white — sets the fill/background; color: var(--primary) — sets text colour; border-color: var(--border) — sets border colour.

**Line 31** — `.btn.secondary:hover { background: #edf2ff; }`  
Select .btn.secondary:hover; background: #edf2ff — sets the fill/background.

**Line 32** — `.btn.danger { background: white; color: #b42336; border-color: #efc8cf; }`  
Select .btn.danger; background: white — sets the fill/background; color: #b42336 — sets text colour; border-color: #efc8cf — sets border colour.

**Line 33** — `.btn.danger:hover { background: #fff0f0; }`  
Select .btn.danger:hover; background: #fff0f0 — sets the fill/background.

**Line 34** — `.btn.small { padding: 7px 11px; font-size: 14px; }`  
Select .btn.small; padding: 7px 11px — sets space inside the element; font-size: 14px — sets text size.

**Line 35** — `.btn.full { width: 100%; }`  
Select .btn.full; width: 100% — sets the element width.

**Line 36** — `.actions { flex-wrap: wrap; }`  
Select .actions; flex-wrap: wrap — lets flex children wrap onto a new row.

**Line 37** — `.text-link { font-weight: 650; }`  
Select .text-link; font-weight: 650 — sets text thickness.

**Line 38** — `.eyebrow { font-size: 12px; font-weight: 800; letter-spacing: 1.6px; text-transform: uppercase; color: var(--primary); }`  
Select .eyebrow; font-size: 12px — sets text size; font-weight: 800 — sets text thickness; letter-spacing: 1.6px — adjusts space between letters; text-transform: uppercase — changes capitalization visually; color: var(--primary) — sets text colour.

**Line 39** — `.muted, small { color: var(--muted); }`  
Select .muted, small; color: var(--muted) — sets text colour.

**Line 40** — `.lead { font-size: 19px; color: var(--muted); max-width: 650px; margin: 16px 0 25px; }`  
Select .lead; font-size: 19px — sets text size; color: var(--muted) — sets text colour; max-width: 650px — limits the width; margin: 16px 0 25px — sets space outside the element (auto can center it).

**Line 41** — `.hero { display: grid; grid-template-columns: 1.06fr .94fr; gap: 55px; align-items: center; padding: 65px 0; }`  
Select .hero; display: grid — chooses the layout mode (flex, grid, block, inline or none); grid-template-columns: 1.06fr .94fr — sets grid column widths; fr shares available space; gap: 55px — sets space between flex/grid children; align-items: center — aligns children across the flex/grid axis; padding: 65px 0 — sets space inside the element.

**Line 42** — `.hero h1 { font-size: clamp(38px, 5vw, 65px); letter-spacing: -2.7px; }`  
Select .hero h1; font-size: clamp(38px, 5vw, 65px) — sets text size; letter-spacing: -2.7px — adjusts space between letters.

**Line 43** — `.hero-note { margin-top: 20px; font-size: 13px; }`  
Select .hero-note; margin-top: 20px — sets space above the element; font-size: 13px — sets text size.

**Line 44** — `.hero-art { background: #e5edfb; border: 1px solid #d6e1f7; padding: 20px; border-radius: 20px; overflow: hidden; }`  
Select .hero-art; background: #e5edfb — sets the fill/background; border: 1px solid #d6e1f7 — sets the border thickness, style and colour; padding: 20px — sets space inside the element; border-radius: 20px — rounds corners; overflow: hidden — controls clipping or scrolling when contents exceed the box.

**Line 45** — `.preview-label { display: flex; justify-content: space-between; gap: 10px; font-size: 11px; letter-spacing: 1px; font-weight: 800; color: #40547b; margin-bottom: 15px; }`  
Select .preview-label; display: flex — chooses the layout mode (flex, grid, block, inline or none); justify-content: space-between — distributes children along the layout axis; gap: 10px — sets space between flex/grid children; font-size: 11px — sets text size; letter-spacing: 1px — adjusts space between letters; font-weight: 800 — sets text thickness; color: #40547b — sets text colour; margin-bottom: 15px — sets space below the element.

**Line 46** — `.preview-label span { letter-spacing: 0; font-weight: 600; }`  
Select .preview-label span; letter-spacing: 0 — adjusts space between letters; font-weight: 600 — sets text thickness.

**Line 47** — `.sample-paper { height: 390px; overflow: hidden; border-radius: 4px; background: white; }`  
Select .sample-paper; height: 390px — sets height; overflow: hidden — controls clipping or scrolling when contents exceed the box; border-radius: 4px — rounds corners; background: white — sets the fill/background.

**Line 48** — `.section { padding: 40px 0; }`  
Select .section; padding: 40px 0 — sets space inside the element.

**Line 49** — `.section-heading { justify-content: space-between; flex-wrap: wrap; margin-bottom: 23px; }`  
Select .section-heading; justify-content: space-between — distributes children along the layout axis; flex-wrap: wrap — lets flex children wrap onto a new row; margin-bottom: 23px — sets space below the element.

**Line 50** — `.cards { display: grid; gap: 20px; margin-top: 20px; }`  
Select .cards; display: grid — chooses the layout mode (flex, grid, block, inline or none); gap: 20px — sets space between flex/grid children; margin-top: 20px — sets space above the element.

**Line 51** — `.cards.three { grid-template-columns: repeat(3, minmax(0, 1fr)); }`  
Select .cards.three; grid-template-columns: repeat(3, minmax(0, 1fr)) — sets grid column widths; fr shares available space.

**Line 52** — `.card { padding: 23px; border: 1px solid var(--border); border-radius: 14px; background: white; box-shadow: 0 3px 10px #1e365508; min-width: 0; }`  
Select .card; padding: 23px — sets space inside the element; border: 1px solid var(--border) — sets the border thickness, style and colour; border-radius: 14px — rounds corners; background: white — sets the fill/background; box-shadow: 0 3px 10px #1e365508 — adds a shadow; min-width: 0 — sets the smallest allowed width.

**Line 53** — `.card p { color: var(--muted); }`  
Select .card p; color: var(--muted) — sets text colour.

**Line 54** — `.feature-number { color: var(--primary); font-size: 25px; font-weight: 800; display: block; margin-bottom: 18px; }`  
Select .feature-number; color: var(--primary) — sets text colour; font-size: 25px — sets text size; font-weight: 800 — sets text thickness; display: block — chooses the layout mode (flex, grid, block, inline or none); margin-bottom: 18px — sets space below the element.

**Line 55** — `.template-thumb { height: 250px; overflow: hidden; background: #e8edf6; border-radius: 7px; border: 1px solid var(--border); margin-bottom: 15px; padding: 12px; }`  
Select .template-thumb; height: 250px — sets height; overflow: hidden — controls clipping or scrolling when contents exceed the box; background: #e8edf6 — sets the fill/background; border-radius: 7px — rounds corners; border: 1px solid var(--border) — sets the border thickness, style and colour; margin-bottom: 15px — sets space below the element; padding: 12px — sets space inside the element.

**Line 56** — `.template-card .btn { margin-top: 8px; }`  
Select .template-card .btn; margin-top: 8px — sets space above the element.

**Line 57** — `.page-title { font-size: clamp(30px, 4vw, 44px); letter-spacing: -1.3px; overflow-wrap: anywhere; }`  
Select .page-title; font-size: clamp(30px, 4vw, 44px) — sets text size; letter-spacing: -1.3px — adjusts space between letters; overflow-wrap: anywhere — allows long words to wrap instead of overflowing.

**Line 58** — `.narrow { max-width: 780px; }`  
Select .narrow; max-width: 780px — limits the width.

**Line 59** — `.narrow .card h2 { margin-top: 22px; }`  
Select .narrow .card h2; margin-top: 22px — sets space above the element.

**Line 60** — `.auth-area { padding: 48px 20px; display: grid; place-items: center; min-height: 65vh; }`  
Select .auth-area; padding: 48px 20px — sets space inside the element; display: grid — chooses the layout mode (flex, grid, block, inline or none); place-items: center — centers/aligns children along both axes; min-height: 65vh — sets the minimum height.

**Line 61** — `.auth-card { width: min(100%, 460px); padding: 32px; }`  
Select .auth-card; width: min(100%, 460px) — sets the element width; padding: 32px — sets space inside the element.

**Line 62** — `.stack, .form-section { display: grid; gap: 14px; }`  
Select .stack, .form-section; display: grid — chooses the layout mode (flex, grid, block, inline or none); gap: 14px — sets space between flex/grid children.

**Line 63** — `.stack { margin: 24px 0; }`  
Select .stack; margin: 24px 0 — sets space outside the element (auto can center it).

**Line 64** — `label { display: block; font-size: 14px; font-weight: 650; min-width: 0; }`  
Select label; display: block — chooses the layout mode (flex, grid, block, inline or none); font-size: 14px — sets text size; font-weight: 650 — sets text thickness; min-width: 0 — sets the smallest allowed width.

**Line 65** — `input:not([type=hidden]), textarea, select { display: block; width: 100%; min-width: 0; border: 1px solid #cbd5e2; border-radius: 7px; background: white; padding: 10px; margin-top: 5px; color: var(--ink); font-weight: 400; }`  
Select input:not([type=hidden]), textarea, select; display: block — chooses the layout mode (flex, grid, block, inline or none); width: 100% — sets the element width; min-width: 0 — sets the smallest allowed width; border: 1px solid #cbd5e2 — sets the border thickness, style and colour; border-radius: 7px — rounds corners; background: white — sets the fill/background; padding: 10px — sets space inside the element; margin-top: 5px — sets space above the element; color: var(--ink) — sets text colour; font-weight: 400 — sets text thickness.

**Line 66** — `input[type=color] { height: 45px; padding: 4px; }`  
Select input[type=color]; height: 45px — sets height; padding: 4px — sets space inside the element.

**Line 67** — `textarea { resize: vertical; }`  
Select textarea; resize: vertical — controls whether textareas can be resized.

**Line 68** — `input:focus, textarea:focus, select:focus { outline: 2px solid #91abff; outline-offset: 1px; }`  
Select input:focus, textarea:focus, select:focus; outline: 2px solid #91abff — adds a visible focus outline; outline-offset: 1px — sets space around the outline.

**Line 69** — `.notices { padding-top: 14px; }`  
Select .notices; padding-top: 14px — sets inside space above the content.

**Line 70** — `.notice { border: 1px solid #b8d8bf; padding: 10px 15px; border-radius: 7px; background: #e8f7ed; color: #215e36; }`  
Select .notice; border: 1px solid #b8d8bf — sets the border thickness, style and colour; padding: 10px 15px — sets space inside the element; border-radius: 7px — rounds corners; background: #e8f7ed — sets the fill/background; color: #215e36 — sets text colour.

**Line 71** — `.notice.error { background: #fff0f0; border-color: #efc8cf; color: #9e2335; }`  
Select .notice.error; background: #fff0f0 — sets the fill/background; border-color: #efc8cf — sets border colour; color: #9e2335 — sets text colour.

**Line 72** — `.count { font-size: 15px; color: var(--primary); background: #e5edff; padding: 4px 8px; border-radius: 10px; }`  
Select .count; font-size: 15px — sets text size; color: var(--primary) — sets text colour; background: #e5edff — sets the fill/background; padding: 4px 8px — sets space inside the element; border-radius: 10px — rounds corners.

**Line 73** — `.file-icon { background: #e5edff; color: var(--primary); border-radius: 10px; padding: 9px 15px; font-size: 32px; display: inline-block; margin-bottom: 16px; }`  
Select .file-icon; background: #e5edff — sets the fill/background; color: var(--primary) — sets text colour; border-radius: 10px — rounds corners; padding: 9px 15px — sets space inside the element; font-size: 32px — sets text size; display: inline-block — chooses the layout mode (flex, grid, block, inline or none); margin-bottom: 16px — sets space below the element.

**Line 74** — `.saved-card h3 { overflow-wrap: anywhere; }`  
Select .saved-card h3; overflow-wrap: anywhere — allows long words to wrap instead of overflowing.

**Line 75** — `.empty { text-align: center; padding: 55px 20px; }`  
Select .empty; text-align: center — aligns text horizontally; padding: 55px 20px — sets space inside the element.

**Line 76** — `.editor-shell { max-width: 1480px; margin: auto; padding: 25px 32px 40px; }`  
Select .editor-shell; max-width: 1480px — limits the width; margin: auto — sets space outside the element (auto can center it); padding: 25px 32px 40px — sets space inside the element.

**Line 77** — `.editor-heading { display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 12px; margin-bottom: 20px; }`  
Select .editor-heading; display: flex — chooses the layout mode (flex, grid, block, inline or none); justify-content: space-between — distributes children along the layout axis; align-items: center — aligns children across the flex/grid axis; flex-wrap: wrap — lets flex children wrap onto a new row; gap: 12px — sets space between flex/grid children; margin-bottom: 20px — sets space below the element.

**Line 78** — `.editor-heading h1 { margin-top: 8px; }`  
Select .editor-heading h1; margin-top: 8px — sets space above the element.

**Line 79** — `.editor-grid { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.12fr); gap: 24px; align-items: start; }`  
Select .editor-grid; display: grid — chooses the layout mode (flex, grid, block, inline or none); grid-template-columns: minmax(0, 1fr) minmax(0, 1.12fr) — sets grid column widths; fr shares available space; gap: 24px — sets space between flex/grid children; align-items: start — aligns children across the flex/grid axis.

**Line 80** — `.editor-form { display: grid; gap: 16px; min-width: 0; }`  
Select .editor-form; display: grid — chooses the layout mode (flex, grid, block, inline or none); gap: 16px — sets space between flex/grid children; min-width: 0 — sets the smallest allowed width.

**Line 81** — `.form-section { padding: 18px; }`  
Select .form-section; padding: 18px — sets space inside the element.

**Line 82** — `.form-section h2 { font-size: 19px; margin: 0; }`  
Select .form-section h2; font-size: 19px — sets text size; margin: 0 — sets space outside the element (auto can center it).

**Line 83** — `.form-section h2 small { font-size: 12px; font-weight: 400; }`  
Select .form-section h2 small; font-size: 12px — sets text size; font-weight: 400 — sets text thickness.

**Line 84** — `.field-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; }`  
Select .field-grid; display: grid — chooses the layout mode (flex, grid, block, inline or none); grid-template-columns: repeat(2, minmax(0, 1fr)) — sets grid column widths; fr shares available space; gap: 12px — sets space between flex/grid children.

**Line 85** — `.repeat-row { border: 1px solid var(--border); background: #f8faff; border-radius: 8px; padding: 12px; margin-bottom: 10px; }`  
Select .repeat-row; border: 1px solid var(--border) — sets the border thickness, style and colour; background: #f8faff — sets the fill/background; border-radius: 8px — rounds corners; padding: 12px — sets space inside the element; margin-bottom: 10px — sets space below the element.

**Line 86** — `.remove-row { background: transparent; color: #a82936; border: 0; margin-top: 8px; font-size: 13px; padding: 4px; }`  
Select .remove-row; background: transparent — sets the fill/background; color: #a82936 — sets text colour; border: 0 — sets the border thickness, style and colour; margin-top: 8px — sets space above the element; font-size: 13px — sets text size; padding: 4px — sets space inside the element.

**Line 87** — `.preview-panel { position: sticky; top: 16px; min-width: 0; background: #e7edf6; border: 1px solid #d9e2f0; border-radius: 12px; padding: 15px; }`  
Select .preview-panel; position: sticky — chooses positioning mode (sticky stays in view while scrolling); top: 16px — sets the distance from the top for positioned elements; min-width: 0 — sets the smallest allowed width; background: #e7edf6 — sets the fill/background; border: 1px solid #d9e2f0 — sets the border thickness, style and colour; border-radius: 12px — rounds corners; padding: 15px — sets space inside the element.

**Line 88** — `.paper-frame { background: #dce4f0; padding: 12px; overflow: auto; max-height: 78vh; border-radius: 6px; }`  
Select .paper-frame; background: #dce4f0 — sets the fill/background; padding: 12px — sets space inside the element; overflow: auto — controls clipping or scrolling when contents exceed the box; max-height: 78vh — limits height; border-radius: 6px — rounds corners.

**Line 89** — `.preview-note { font-size: 13px; text-align: center; margin: 12px 0 0; }`  
Select .preview-note; font-size: 13px — sets text size; text-align: center — aligns text horizontally; margin: 12px 0 0 — sets space outside the element (auto can center it).

**Line 90** — `.preview-page .paper-frame { max-width: 840px; margin: auto; max-height: none; }`  
Select .preview-page .paper-frame; max-width: 840px — limits the width; margin: auto — sets space outside the element (auto can center it); max-height: none — limits height.

**Line 91** — `.site-footer { background: white; margin-top: 35px; border-top: 1px solid var(--border); padding: 23px 0; color: var(--muted); font-size: 13px; }`  
Select .site-footer; background: white — sets the fill/background; margin-top: 35px — sets space above the element; border-top: 1px solid var(--border) — sets the top border; padding: 23px 0 — sets space inside the element; color: var(--muted) — sets text colour; font-size: 13px — sets text size.

**Line 92** — `.footer-inner { justify-content: space-between; flex-wrap: wrap; }`  
Select .footer-inner; justify-content: space-between — distributes children along the layout axis; flex-wrap: wrap — lets flex children wrap onto a new row.

**Line 93** — `@media (max-width: 900px) {`  
Start a conditional rule: @media (max-width: 900px) ; nested styles apply only under this condition.

**Line 94** — `.hero { grid-template-columns: 1fr; gap: 25px; padding: 40px 0; }`  
Select .hero; grid-template-columns: 1fr — sets grid column widths; fr shares available space; gap: 25px — sets space between flex/grid children; padding: 40px 0 — sets space inside the element.

**Line 95** — `.hero-art { max-width: 520px; width: 100%; }`  
Select .hero-art; max-width: 520px — limits the width; width: 100% — sets the element width.

**Line 96** — `.editor-grid { grid-template-columns: 1fr; }`  
Select .editor-grid; grid-template-columns: 1fr — sets grid column widths; fr shares available space.

**Line 97** — `.preview-panel { position: static; }`  
Select .preview-panel; position: static — chooses positioning mode (sticky stays in view while scrolling).

**Line 98** — `.cards.three { grid-template-columns: repeat(2, minmax(0, 1fr)); }`  
Select .cards.three; grid-template-columns: repeat(2, minmax(0, 1fr)) — sets grid column widths; fr shares available space.

**Line 99** — `.nav { flex-wrap: wrap; padding: 12px 0; }`  
Select .nav; flex-wrap: wrap — lets flex children wrap onto a new row; padding: 12px 0 — sets space inside the element.

**Line 100** — `}`  
Close the current rule or conditional block.

**Line 101** — `@media (max-width: 580px) {`  
Start a conditional rule: @media (max-width: 580px) ; nested styles apply only under this condition.

**Line 102** — `.wrap { width: calc(100% - 30px); }`  
Select .wrap; width: calc(100% - 30px) — sets the element width.

**Line 103** — `.nav-links { gap: 10px 15px; }`  
Select .nav-links; gap: 10px 15px — sets space between flex/grid children.

**Line 104** — `.hero h1 { letter-spacing: -1.5px; }`  
Select .hero h1; letter-spacing: -1.5px — adjusts space between letters.

**Line 105** — `.cards.three, .field-grid { grid-template-columns: 1fr; }`  
Select .cards.three, .field-grid; grid-template-columns: 1fr — sets grid column widths; fr shares available space.

**Line 106** — `.editor-shell { padding: 18px 12px; }`  
Select .editor-shell; padding: 18px 12px — sets space inside the element.

**Line 107** — `.preview-panel { padding: 8px; }`  
Select .preview-panel; padding: 8px — sets space inside the element.

**Line 108** — `.paper-frame { padding: 4px; }`  
Select .paper-frame; padding: 4px — sets space inside the element.

**Line 109** — `.sample-paper { height: 300px; }`  
Select .sample-paper; height: 300px — sets height.

**Line 110** — `}`  
Close the current rule or conditional block.


## static/css/resume.css

**Line 1** — `/* Resume designs are independent of the surrounding website. */`  
Resume designs are independent of the surrounding website. (comment; not a CSS rule).

**Line 2** — `.resume-paper {`  
Select .resume-paper and start the style block.

**Line 3** — `--accent: #244e91;`  
Inside the current CSS rule, --accent: #244e91 — defines a reusable CSS custom property.

**Line 4** — `--cv-size: 12pt;`  
Inside the current CSS rule, --cv-size: 12pt — defines a reusable CSS custom property.

**Line 5** — `width: 100%; max-width: 210mm; min-height: 275mm;`  
Inside the current CSS rule, width: 100% — sets the element width; max-width: 210mm — limits the width; min-height: 275mm — sets the minimum height.

**Line 6** — `margin: 0 auto; padding: 8%; background: white; color: #202630;`  
Inside the current CSS rule, margin: 0 auto — sets space outside the element (auto can center it); padding: 8% — sets space inside the element; background: white — sets the fill/background; color: #202630 — sets text colour.

**Line 7** — `font: var(--cv-size)/1.42 Arial, sans-serif;`  
Inside the current CSS rule, font: var(--cv-size)/1.42 Arial, sans-serif — sets font size, line height and typeface together.

**Line 8** — `overflow-wrap: anywhere; box-shadow: 0 2px 9px #17243b18;`  
Inside the current CSS rule, overflow-wrap: anywhere — allows long words to wrap instead of overflowing; box-shadow: 0 2px 9px #17243b18 — adds a shadow.

**Line 9** — `}`  
Close the current rule or conditional block.

**Line 10** — `.resume-paper h1 { font-size: 2em; letter-spacing: -.03em; margin: 0 0 .25em; }`  
Select .resume-paper h1; font-size: 2em — sets text size; letter-spacing: -.03em — adjusts space between letters; margin: 0 0 .25em — sets space outside the element (auto can center it).

**Line 11** — `.resume-paper h2 { font-size: 1.08em; margin: 0 0 .45em; color: var(--accent); border-bottom: 1px solid var(--accent); padding-bottom: .2em; }`  
Select .resume-paper h2; font-size: 1.08em — sets text size; margin: 0 0 .45em — sets space outside the element (auto can center it); color: var(--accent) — sets text colour; border-bottom: 1px solid var(--accent) — sets the bottom border; padding-bottom: .2em — sets inside space below the content.

**Line 12** — `.resume-paper h3 { font-size: 1em; margin: 0 0 .1em; }`  
Select .resume-paper h3; font-size: 1em — sets text size; margin: 0 0 .1em — sets space outside the element (auto can center it).

**Line 13** — `.resume-paper p { font-size: 1em; color: inherit; margin: 0 0 .35em; white-space: pre-line; }`  
Select .resume-paper p; font-size: 1em — sets text size; color: inherit — sets text colour; margin: 0 0 .35em — sets space outside the element (auto can center it); white-space: pre-line — controls wrapping and line-break handling.

**Line 14** — `.cv-header { margin-bottom: 1.25em; }`  
Select .cv-header; margin-bottom: 1.25em — sets space below the element.

**Line 15** — `.cv-contact, .resume-paper .cv-meta { font-size: .88em; color: #4f5865; }`  
Select .cv-contact, .resume-paper .cv-meta; font-size: .88em — sets text size; color: #4f5865 — sets text colour.

**Line 16** — `.cv-section { margin-bottom: .95em; }`  
Select .cv-section; margin-bottom: .95em — sets space below the element.

**Line 17** — `.cv-entry { margin-bottom: .6em; }`  
Select .cv-entry; margin-bottom: .6em — sets space below the element.

**Line 18** — `.classic .cv-header { text-align: center; color: #202630; border-bottom: 2px solid #202630; padding-bottom: .6em; }`  
Select .classic .cv-header; text-align: center — aligns text horizontally; color: #202630 — sets text colour; border-bottom: 2px solid #202630 — sets the bottom border; padding-bottom: .6em — sets inside space below the content.

**Line 19** — `.classic h2 { text-transform: uppercase; letter-spacing: .04em; }`  
Select .classic h2; text-transform: uppercase — changes capitalization visually; letter-spacing: .04em — adjusts space between letters.

**Line 20** — `.modern .cv-header { background: var(--accent); color: white; padding: 1.15em; margin-bottom: 1.4em; }`  
Select .modern .cv-header; background: var(--accent) — sets the fill/background; color: white — sets text colour; padding: 1.15em — sets space inside the element; margin-bottom: 1.4em — sets space below the element.

**Line 21** — `.modern .cv-contact { color: white; }`  
Select .modern .cv-contact; color: white — sets text colour.

**Line 22** — `.modern h2 { border-bottom: 0; border-left: 4px solid var(--accent); padding-left: .5em; }`  
Select .modern h2; border-bottom: 0 — sets the bottom border; border-left: 4px solid var(--accent) — sets the left border; padding-left: .5em — sets inside space to the left of the content.

**Line 23** — `.professional .cv-header { border-bottom: 4px solid var(--accent); padding-bottom: .7em; }`  
Select .professional .cv-header; border-bottom: 4px solid var(--accent) — sets the bottom border; padding-bottom: .7em — sets inside space below the content.

**Line 24** — `.professional .cv-header h1 { color: var(--accent); }`  
Select .professional .cv-header h1; color: var(--accent) — sets text colour.

**Line 25** — `.professional .cv-body { display: grid; grid-template-columns: minmax(0, 1.7fr) minmax(0, 1fr); gap: 1em; }`  
Select .professional .cv-body; display: grid — chooses the layout mode (flex, grid, block, inline or none); grid-template-columns: minmax(0, 1.7fr) minmax(0, 1fr) — sets grid column widths; fr shares available space; gap: 1em — sets space between flex/grid children.

**Line 26** — `.professional .cv-body:has(.cv-primary:only-child) { grid-template-columns: 1fr; }`  
Select .professional .cv-body:has(.cv-primary:only-child); grid-template-columns: 1fr — sets grid column widths; fr shares available space.

**Line 27** — `.professional .cv-side { background: #eef2f7; padding: .7em; align-self: start; }`  
Select .professional .cv-side; background: #eef2f7 — sets the fill/background; padding: .7em — sets space inside the element; align-self: start — aligns this item within its layout.

**Line 28** — `.professional h2 { border-bottom: 0; }`  
Select .professional h2; border-bottom: 0 — sets the bottom border.

**Line 29** — `/* Thumbnails display actual resume content at a smaller scale. */`  
Thumbnails display actual resume content at a smaller scale. (comment; not a CSS rule).

**Line 30** — `.sample-paper .resume-paper { min-height: 100%; font-size: 10px; padding: 7%; }`  
Select .sample-paper .resume-paper; min-height: 100% — sets the minimum height; font-size: 10px — sets text size; padding: 7% — sets space inside the element.

**Line 31** — `.template-thumb .resume-paper { min-height: 100%; font-size: 6.8px; padding: 7%; }`  
Select .template-thumb .resume-paper; min-height: 100% — sets the minimum height; font-size: 6.8px — sets text size; padding: 7% — sets space inside the element.

**Line 32** — `@media screen and (max-width: 580px) {`  
Start a conditional rule: @media screen and (max-width: 580px) ; nested styles apply only under this condition.

**Line 33** — `#resume-preview { font-size: calc(var(--cv-size) * .78); min-height: 420px; padding: 5%; }`  
Select #resume-preview; font-size: calc(var(--cv-size) * .78) — sets text size; min-height: 420px — sets the minimum height; padding: 5% — sets space inside the element.

**Line 34** — `}`  
Close the current rule or conditional block.

**Line 35** — `/* Browser Save as PDF: only the resume is visible, in natural page flow. */`  
Browser Save as PDF: only the resume is visible, in natural page flow. (comment; not a CSS rule).

**Line 36** — `@page { size: A4; margin: 15mm; }`  
Select @page; size: A4 — sets the printed page size; margin: 15mm — sets space outside the element (auto can center it).

**Line 37** — `@media print {`  
Start a conditional rule: @media print ; nested styles apply only under this condition.

**Line 38** — `body { background: white; }`  
Select body; background: white — sets the fill/background.

**Line 39** — `.site-header, .site-footer, .notices, .editor-heading, .editor-form,`  
Inside the current CSS rule, and start the style block.

**Line 40** — `.preview-label, .preview-note, .preview-page > .section-heading { display: none !important; }`  
Select .preview-label, .preview-note, .preview-page > .section-heading; display: none !important — chooses the layout mode (flex, grid, block, inline or none).

**Line 41** — `main, .editor-shell, .editor-grid, .preview-panel, .paper-frame, .preview-page {`  
Select main, .editor-shell, .editor-grid, .preview-panel, .paper-frame, .preview-page and start the style block.

**Line 42** — `display: block !important; position: static; width: auto; max-width: none;`  
Inside the current CSS rule, display: block !important — chooses the layout mode (flex, grid, block, inline or none); position: static — chooses positioning mode (sticky stays in view while scrolling); width: auto — sets the element width; max-width: none — limits the width.

**Line 43** — `max-height: none; margin: 0; padding: 0; border: 0; overflow: visible; background: white;`  
Inside the current CSS rule, max-height: none — limits height; margin: 0 — sets space outside the element (auto can center it); padding: 0 — sets space inside the element; border: 0 — sets the border thickness, style and colour; overflow: visible — controls clipping or scrolling when contents exceed the box; background: white — sets the fill/background.

**Line 44** — `}`  
Close the current rule or conditional block.

**Line 45** — `#resume-preview { width: 100%; max-width: none; min-height: 0; padding: 0; margin: 0; box-shadow: none; print-color-adjust: exact; -webkit-print-color-adjust: exact; }`  
Select #resume-preview; width: 100% — sets the element width; max-width: none — limits the width; min-height: 0 — sets the minimum height; padding: 0 — sets space inside the element; margin: 0 — sets space outside the element (auto can center it); box-shadow: none — adds a shadow; print-color-adjust: exact — requests that printed colours match screen colours; -webkit-print-color-adjust: exact — Chromium/WebKit version of the print colour hint.

**Line 46** — `.resume-paper h2, .resume-paper h3 { break-after: avoid; }`  
Select .resume-paper h2, .resume-paper h3; break-after: avoid — controls page breaks after an element.

**Line 47** — `.cv-entry { break-inside: avoid; }`  
Select .cv-entry; break-inside: avoid — discourages page breaks within an entry.

**Line 48** — `.cv-header { break-inside: avoid; }`  
Select .cv-header; break-inside: avoid — discourages page breaks within an entry.

**Line 49** — `.professional .cv-side { print-color-adjust: exact; -webkit-print-color-adjust: exact; }`  
Select .professional .cv-side; print-color-adjust: exact — requests that printed colours match screen colours; -webkit-print-color-adjust: exact — Chromium/WebKit version of the print colour hint.

**Line 50** — `}`  
Close the current rule or conditional block.


## test_app.py

**Line 1** — `"""Run with python -m unittest -v after installing requirements."""`  
Docstring tells you how to run this optional test suite.

**Line 2** — `import json`  
Import JSON to build valid resume payloads.

**Line 3** — `import tempfile`  
Import tempfile for temporary test folders.

**Line 4** — `import unittest`  
Import Python's built-in unit testing module.

**Line 5** — `from pathlib import Path`  
Import Path for constructing temporary database paths.

**Line 6** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 7** — `import database`  
Import the database module so tests can change its database path.

**Line 8** — `from app import app`  
Import the actual Flask application under test.

**Line 9** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 10** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 11** — `class ResumeCraftTests(unittest.TestCase):`  
Define a unittest test case class; production code does not need classes, but unittest uses them.

**Line 12** — `def setUp(self):`  
setUp runs before each test method.

**Line 13** — `# Each test gets a fresh database, separate from real resumes.`  
Comment for the programmer: Each test gets a fresh database, separate from real resumes.. It is not executed.

**Line 14** — `self.folder = tempfile.TemporaryDirectory()`  
Create an isolated temporary folder.

**Line 15** — `self.original = database.DATABASE`  
Remember the original database path.

**Line 16** — `database.DATABASE = Path(self.folder.name) / 'test.db'`  
Point the database module at a fresh test database.

**Line 17** — `database.init_db()`  
Create tables in the temporary database.

**Line 18** — `app.config['TESTING'] = True`  
Enable Flask's testing mode.

**Line 19** — `self.client = app.test_client()`  
Create a Flask test client that makes requests without a browser.

**Line 20** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 21** — `def tearDown(self):`  
tearDown runs after each test.

**Line 22** — `database.DATABASE = self.original`  
Restore the original database path.

**Line 23** — `self.folder.cleanup()`  
Remove the temporary folder and its test data.

**Line 24** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 25** — `def post(self, url, fields=None):`  
Define a helper for submitting POST requests with a valid CSRF token.

**Line 26** — `with self.client.session_transaction() as session:`  
Open the test client's session context.

**Line 27** — `token = session.get('csrf')`  
Read its current CSRF token.

**Line 28** — `if not token:`  
Check whether the token is missing.

**Line 29** — `self.client.get('/')`  
Visit the homepage so Flask renders a token.

**Line 30** — `with self.client.session_transaction() as session:`  
Open the session again.

**Line 31** — `token = session['csrf']`  
Retrieve the newly generated token.

**Line 32** — `return self.client.post(url, data={'csrf_token': token, **(fields or {})})`  
POST the token and any supplied fields; ** expands the fields dictionary.

**Line 33** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 34** — `def register(self, email='demo@example.com'):`  
Define a registration helper with a fictional default email.

**Line 35** — `return self.post('/register', {'name': 'Demo Student', 'email': email,`  
Submit a registration request with name and email.

**Line 36** — `'password': 'password123', 'confirm': 'password123'})`  
Supply the matching test password and confirmation.

**Line 37** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 38** — `def login(self, email='demo@example.com'):`  
Define a login helper for the same test account.

**Line 39** — `return self.post('/login', {'email': email, 'password': 'password123'})`  
Submit email and password to the login route.

**Line 40** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 41** — `def resume_fields(self, title='My Resume'):`  
Define a helper returning a complete sample editor payload.

**Line 42** — `return {'title': title, 'template': 'modern', 'color': '#244e91', 'font_size': '12',`  
Create a dictionary with title, template, colour and size.

**Line 43** — `'resume_data': json.dumps({'name': 'Demo Student', 'education': [{'school': 'College'}]})}`  
Encode fictional resume data as JSON inside the dictionary.

**Line 44** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 45** — `def test_registration_login_logout(self):`  
Define the test that checks registration, login and logout.

**Line 46** — `self.assertEqual(self.register().status_code, 302)`  
Expect a 302 redirect on successful registration.

**Line 47** — `self.assertIn(b'already registered', self.register().data)`  
Expect the duplicate email response to contain the duplicate-registration error.

**Line 48** — `self.assertIn(b'Incorrect', self.post('/login', {'email': 'demo@example.com', 'password': 'wrong'}).data)`  
Expect incorrect credentials to show an error.

**Line 49** — `self.assertEqual(self.login().status_code, 302)`  
Expect valid login to redirect.

**Line 50** — `self.assertIn(b'Demo Student', self.client.get('/dashboard').data)`  
Expect the dashboard to display the registered user's name.

**Line 51** — `db = database.connect()`  
Open the temporary test database.

**Line 52** — `self.assertNotEqual(db.execute('SELECT password FROM users').fetchone()[0], 'password123')`  
Assert stored password is not the plaintext password.

**Line 53** — `db.close()`  
Close the database connection.

**Line 54** — `self.assertEqual(self.post('/logout').status_code, 302)`  
Check POST logout returns a redirect.

**Line 55** — `self.assertEqual(self.client.get('/dashboard').status_code, 302)`  
Confirm the dashboard requires login again.

**Line 56** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 57** — `def test_crud(self):`  
Define a test for the four CRUD actions.

**Line 58** — `self.register()`  
Register the test user.

**Line 59** — `self.login()`  
Log in as the test user.

**Line 60** — `response = self.post('/resume/new', self.resume_fields())`  
Submit a new resume and keep its response.

**Line 61** — `self.assertEqual(response.status_code, 302)`  
Assert that save redirects.

**Line 62** — `self.assertIn('/resume/1/edit', response.location)`  
Confirm the redirect points to the newly created resume's edit URL.

**Line 63** — `self.assertIn(b'My Resume', self.client.get('/dashboard').data)`  
Confirm the dashboard lists the resume title.

**Line 64** — `self.assertEqual(self.client.get('/resume/1').status_code, 200)`  
Confirm reading that resume returns HTTP 200.

**Line 65** — `self.assertEqual(self.post('/resume/1/edit', self.resume_fields('Updated')).status_code, 302)`  
Update the resume title and expect a redirect.

**Line 66** — `self.assertIn(b'Updated', self.client.get('/resume/1').data)`  
Confirm the preview contains the updated title.

**Line 67** — `self.assertEqual(self.post('/resume/1/delete').status_code, 302)`  
Delete the resume and expect a redirect.

**Line 68** — `self.assertEqual(self.client.get('/resume/1').status_code, 404)`  
Confirm the deleted resume can no longer be read.

**Line 69** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 70** — `def test_ownership_and_csrf(self):`  
Define the access-control and CSRF test.

**Line 71** — `self.register()`  
Register the first user.

**Line 72** — `self.login()`  
Log in as the first user.

**Line 73** — `self.post('/resume/new', self.resume_fields())`  
Save a resume belonging to the first user.

**Line 74** — `self.assertEqual(self.client.post('/resume/1/delete').status_code, 400)`  
Send a delete POST without the helper's token; expect 400.

**Line 75** — `self.post('/logout')`  
Log out the first account.

**Line 76** — `self.register('other@example.com')`  
Register a different account.

**Line 77** — `self.login('other@example.com')`  
Log in as the other account.

**Line 78** — `self.assertEqual(self.client.get('/resume/1').status_code, 404)`  
Expect 404 when the second account tries to view the first account's resume.

**Line 79** — `self.assertEqual(self.post('/resume/1/edit', self.resume_fields()).status_code, 404)`  
Expect 404 when the second account tries to edit it.

**Line 80** — `self.assertEqual(self.post('/resume/1/delete').status_code, 404)`  
Expect 404 when the second account tries to delete it.

**Line 81** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 82** — `def test_invalid_resume(self):`  
Define a test for invalid settings.

**Line 83** — `self.register()`  
Register a fresh account.

**Line 84** — `self.login()`  
Log in.

**Line 85** — `fields = self.resume_fields()`  
Get a normal test form payload.

**Line 86** — `fields['color'] = 'not-a-color'`  
Replace the valid hexadecimal colour with an invalid string.

**Line 87** — `self.assertEqual(self.post('/resume/new', fields).status_code, 400)`  
Submit and expect HTTP 400.

**Line 88** — `self.assertIn(b'No resumes yet', self.client.get('/dashboard').data)`  
Confirm no resume was saved.

**Line 89** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 90** — `(blank)`  
Blank line for readability; does not perform an operation.

**Line 91** — `if __name__ == '__main__':`  
Check whether the test file is executed directly.

**Line 92** — `unittest.main()`  
Run unittest's test runner.


## requirements.txt

**Line 1** — `Flask>=3.0,<4.0`  
Dependency rule: pip installs Flask version 3.x, including Jinja2 and Werkzeug automatically.


## .gitignore

**Line 1** — `venv/`  
Git exclusion pattern: venv/ should remain local and not be committed to version control.

**Line 2** — `.venv/`  
Git exclusion pattern: .venv/ should remain local and not be committed to version control.

**Line 3** — `__pycache__/`  
Git exclusion pattern: __pycache__/ should remain local and not be committed to version control.

**Line 4** — `*.pyc`  
Git exclusion pattern: *.pyc should remain local and not be committed to version control.

**Line 5** — `database.db`  
Git exclusion pattern: database.db should remain local and not be committed to version control.

**Line 6** — `.env`  
Git exclusion pattern: .env should remain local and not be committed to version control.


## Supporting documents
README.md is the setup and troubleshooting manual. PROJECT_REPORT.md is the academic documentation, including diagrams and viva answers. CODE_GUIDE.md is this explanation guide; it is not executed by the program. The images folder is reserved for future assets; current previews are generated with HTML and CSS. database.db is generated at runtime and is intentionally not included.
