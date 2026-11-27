"""ResumeCraft: Flask routes, authentication and resume CRUD."""
import json
import os
import re
import secrets
import sqlite3
from contextlib import closing

from flask import Flask, abort, flash, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash
from database import connect, init_db

app = Flask(__name__)
# For a classroom demo, generate a key if no environment variable is set.
app.secret_key = os.environ.get('RESUME_SECRET_KEY') or secrets.token_hex(32)
app.config.update(SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE='Lax',
                  MAX_CONTENT_LENGTH=512 * 1024)
init_db()

TEMPLATES = ('classic', 'modern', 'professional')
TEXT_FIELDS = ('name', 'email', 'phone', 'location', 'linkedin', 'github',
               'objective', 'technical', 'soft', 'languages')
GROUPS = {
    'education': ('school', 'degree', 'year', 'grade'),
    'projects': ('name', 'description', 'technologies'),
    'experience': ('company', 'position', 'duration', 'description'),
    'certifications': ('name', 'issuer')
}


def blank_resume():
    data = {key: '' for key in TEXT_FIELDS}
    for group in GROUPS:
        data[group] = []
    return data


def clean_resume(raw):
    """Accept only known fields, strings and up to 20 entries per section."""
    if not isinstance(raw, dict):
        raise ValueError('Invalid resume data.')
    data = blank_resume()
    for key in TEXT_FIELDS:
        value = raw.get(key, '')
        if not isinstance(value, str) or len(value) > 3000:
            raise ValueError('Invalid or overly long text field.')
        data[key] = value.strip()
    for group, fields in GROUPS.items():
        rows = raw.get(group, [])
        if not isinstance(rows, list) or len(rows) > 20:
            raise ValueError('A section may contain at most 20 entries.')
        for row in rows:
            if not isinstance(row, dict):
                raise ValueError('Invalid section entry.')
            entry = {}
            for field in fields:
                value = row.get(field, '')
                if not isinstance(value, str) or len(value) > 3000:
                    raise ValueError('Invalid or overly long section field.')
                entry[field] = value.strip()
            if any(entry.values()):
                data[group].append(entry)
    return data


@app.context_processor
def template_helpers():
    # Make the same CSRF token available to every HTML form.
    if 'csrf' not in session:
        session['csrf'] = secrets.token_hex(24)
    return {'csrf_token': session['csrf']}


@app.before_request
def protect_forms():
    if request.method == 'POST':
        expected = session.get('csrf', '')
        received = request.form.get('csrf_token', '')
        if not expected or not secrets.compare_digest(expected, received):
            abort(400, description='Invalid form token. Reload the page and try again.')


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/templates')
def gallery():
    return render_template('gallery.html')


@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        confirm = request.form.get('confirm', '')
        if not name or len(name) > 100 or len(email) > 254 or not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+', email):
            flash('Enter a valid name and email.', 'error')
        elif not 8 <= len(password) <= 128 or password != confirm:
            flash('Passwords must match and contain 8–128 characters.', 'error')
        else:
            try:
                with closing(connect()) as db, db:
                    db.execute('INSERT INTO users (name, email, password) VALUES (?, ?, ?)',
                               (name, email, generate_password_hash(password)))
                flash('Account created. Please log in.', 'success')
                return redirect(url_for('login'))
            except sqlite3.IntegrityError:
                flash('That email is already registered.', 'error')
    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        with closing(connect()) as db:
            user = db.execute('SELECT * FROM users WHERE email = ?', (email,)).fetchone()
        if user and len(password) <= 128 and check_password_hash(user['password'], password):
            pending_template = session.get('pending_template')
            session.clear()
            session['user_id'] = user['id']
            session['name'] = user['name']
            if pending_template in TEMPLATES:
                return redirect(url_for('new_resume', template=pending_template))
            return redirect(url_for('dashboard'))
        flash('Incorrect email or password.', 'error')
    return render_template('login.html')


@app.post('/logout')
def logout():
    session.clear()
    return redirect(url_for('home'))


@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    with closing(connect()) as db:
        resumes = db.execute('SELECT * FROM resumes WHERE user_id = ? ORDER BY updated_at DESC, id DESC',
                             (session['user_id'],)).fetchall()
    return render_template('dashboard.html', resumes=resumes)


def owned_resume(resume_id):
    # Check the ID AND the owner, not just the resume ID.
    with closing(connect()) as db:
        row = db.execute('SELECT * FROM resumes WHERE id = ? AND user_id = ?',
                         (resume_id, session['user_id'])).fetchone()
    if row is None:
        abort(404)
    return row


def read_form():
    title = request.form.get('title', '').strip()
    template = request.form.get('template', 'classic')
    color = request.form.get('color', '#244e91')
    size = int(request.form.get('font_size', '12'))
    if not title or len(title) > 100 or template not in TEMPLATES:
        raise ValueError('Enter a title and select a valid template.')
    if not re.fullmatch(r'#[0-9a-fA-F]{6}', color) or not 10 <= size <= 14:
        raise ValueError('Invalid customization settings.')
    data = clean_resume(json.loads(request.form.get('resume_data', '')))
    return title, json.dumps(data, ensure_ascii=False), template, color, size


def editor(resume_id=None):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    if resume_id is None:
        template = request.args.get('template', 'classic')
        if template not in TEMPLATES:
            template = 'classic'
        resume = {'title': 'My Resume', 'template': template, 'color': '#202630' if template == 'classic' else '#244e91', 'font_size': 12}
        data = blank_resume()
    else:
        resume = owned_resume(resume_id)
        data = json.loads(resume['resume_data'])
    if request.method == 'POST':
        try:
            values = read_form()
        except (ValueError, TypeError):
            flash('Resume was not saved. Check the title, field lengths and settings.', 'error')
            return render_template('builder.html', resume=resume, data=data), 400
        with closing(connect()) as db, db:
            if resume_id is None:
                cursor = db.execute('''INSERT INTO resumes
                    (title, resume_data, template, color, font_size, user_id)
                    VALUES (?, ?, ?, ?, ?, ?)''', (*values, session['user_id']))
                resume_id = cursor.lastrowid
            else:
                db.execute('''UPDATE resumes SET title=?, resume_data=?, template=?, color=?,
                    font_size=?, updated_at=CURRENT_TIMESTAMP WHERE id=? AND user_id=?''',
                           (*values, resume_id, session['user_id']))
        flash('Resume saved successfully.', 'success')
        return redirect(url_for('edit_resume', resume_id=resume_id))
    return render_template('builder.html', resume=resume, data=data)


@app.route('/resume/new', methods=['GET', 'POST'])
def new_resume():
    if 'user_id' not in session:
        template = request.args.get('template', 'classic')
        session['pending_template'] = template if template in TEMPLATES else 'classic'
        return redirect(url_for('login'))
    return editor()


@app.route('/resume/<int:resume_id>/edit', methods=['GET', 'POST'])
def edit_resume(resume_id):
    return editor(resume_id)


@app.route('/resume/<int:resume_id>')
def preview(resume_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    resume = owned_resume(resume_id)
    return render_template('preview.html', resume=resume, data=json.loads(resume['resume_data']))


@app.post('/resume/<int:resume_id>/delete')
def delete_resume(resume_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    owned_resume(resume_id)
    with closing(connect()) as db, db:
        db.execute('DELETE FROM resumes WHERE id = ? AND user_id = ?', (resume_id, session['user_id']))
    flash('Resume deleted.', 'success')
    return redirect(url_for('dashboard'))


if __name__ == '__main__':
    app.run()  # Local development server, debug mode off.
