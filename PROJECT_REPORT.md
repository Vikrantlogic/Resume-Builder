# ResumeCraft — A Web-Based Resume Builder

**Minor project | BCA, Semester III**

Submitted by: ____________________  
Roll number: ____________________  
Department / college: ____________________  
Submitted to: ____________________

## Abstract

ResumeCraft is a web application that helps students and job seekers create professional resumes without manually formatting a document. A user can register, log in, enter personal and academic details, select one of three resume templates, adjust heading colour and font size, preview the resume in real time, and save, edit or delete resumes. JavaScript renders the preview and Flask processes form requests. SQLite stores user accounts and resume information. The browser's print feature exports the resume as an A4 PDF. The project demonstrates client-server architecture, database operations, authentication and responsive design using beginner-friendly technologies.

## Introduction and problem statement

Students often struggle to organize their education, skills and projects into a consistent resume. Word processors require manual formatting, and some online tools require subscriptions. A small local web-based system can separate data entry from layout design, simplify editing and provide reusable designs without paid services.

## Objectives

- Provide an easy resume creation form with live preview.
- Support three visually distinct templates and basic customization.
- Secure user accounts and allow users to manage only their own resumes.
- Store data persistently and provide A4 PDF export.
- Demonstrate basic full-stack development and CRUD operations.

## Scope

The application is designed for local use and classroom demonstration. It handles accounts and resume data, not recruitment, automated job applications or AI-generated qualifications. Resume information remains local in SQLite. Internet is needed to install dependencies initially, but no paid service is needed at runtime.

## Hardware and software requirements

A regular Windows 11 laptop, 4 GB RAM or more recommended, available storage for Python and the project, a keyboard and display. Software: Python 3.10+, Flask 3.x, SQLite (included with Python), VS Code and a current browser with JavaScript and PDF printing support.

## Technologies and modules

| Technology / module | Responsibility |
|---|---|
| HTML and Jinja2 | Forms, page content and dynamic server-rendered information |
| CSS | Website layout, responsive rules, resume designs and print styles |
| JavaScript | Live preview, dynamic rows, sample information and customization |
| Flask / Python | Routes, requests, authentication, validation and CRUD |
| Werkzeug | Password hashing and verification |
| SQLite | Persistent user and resume records |
| Browser PDF printing | Text-based A4 resume export |

## Functional requirements

A visitor can browse the home page and template gallery. Registered users can create, read, update and delete their resumes; choose a template; enter personal details, objective, education, skills, projects, experience, certifications and languages; and export a resume to PDF. Empty sections are hidden. Users can load fictional sample information after confirmation.

## Non-functional requirements

Simple navigation, responsive layouts, clear source code, password hashing, parameterized queries, CSRF protection, ownership checks and server-side validation. The application should run locally without external APIs. Production features such as HTTPS deployment and rate limiting are outside this project scope.

## System architecture

```text
+-------------------------------+
| User / browser                |
| HTML + CSS + JavaScript       |
| Live preview and PDF printing |
+---------------+---------------+
                | HTTP GET / POST
                v
+---------------+---------------+
| Flask / Python                |
| Routes, sessions, validation  |
| Jinja2 renders HTML           |
+---------------+---------------+
                | SQL via sqlite3
                v
+---------------+---------------+
| SQLite database.db            |
| users + resumes               |
+-------------------------------+
```

The browser sends requests to Flask; Flask validates the request, reads or writes SQLite as needed, and returns HTML or a redirect. The preview updates locally without asking Flask for every keystroke.

## Database schema and ER diagram

```text
USERS                               RESUMES
+--------------------+              +--------------------+
| id  (PK)           |  1        N  | id (PK)            |
| name               |--------------| user_id (FK)       |
| email (UNIQUE)     |              | title              |
| password (hash)    |              | resume_data (JSON) |
+--------------------+              | template           |
                                    | color              |
                                    | font_size          |
                                    | created_at         |
                                    | updated_at         |
                                    +--------------------+
```

A primary key uniquely identifies a row. The foreign key `resumes.user_id` references `users.id`. One user can have many resumes, but each resume belongs to exactly one user. The password column stores a hash, not a plain password. Resume sections are stored as JSON text to keep the schema simple. SQLite foreign-key enforcement and cascading deletion maintain the relationship.

## Data flow diagram (Level 0)

```text
[User] -- credentials / details / selected template --> (ResumeCraft)
[User] <-- HTML pages / preview / PDF ----------------- (ResumeCraft)
```

## Data flow diagram (Level 1)

```text
[User] --> (1. Register / Log in) <----> [D1 Users]
   |
   +----> (2. Enter data / select template) --> (3. Live preview)
   |             |                                      |
   |             v                                      v
   +----> (4. Save / edit / delete) <----> [D2 Resumes] (5. Print PDF)
                 ^                                      |
                 |                                      v
                 +------- saved data ---------------- [User]
```

Process 4 uses the authenticated user's ID and validates resume ownership. Process 3 and 5 are performed in the browser. The diagram is a simplified teaching representation of the implemented routes.

## Use cases and workflow

Visitor: browse home/about/templates, register, log in. Authenticated user: create, view, edit, customize, save, export or delete own resumes, log out.

```text
Start -> Home -> Register / Log in -> Dashboard -> Create resume
  -> Fill details -> Choose design -> Live preview -> Save
  -> Dashboard -> View / Edit / Delete or Export PDF -> Log out
```

## Testing report

| Test | Result in build environment |
|---|---|
| Python syntax and JavaScript syntax | Passed |
| SQLite initialization, insert/read, foreign key, cascade delete | Passed |
| Jinja template rendering with fictional fixture data | Passed |
| Chromium preview, sample load, dynamic education rows, all templates and customization | Passed on fixture-rendered pages |
| HTML text injection displayed as text | Passed on fixture-rendered editor |
| Mobile horizontal-overflow check at 390px | Passed on fixture-rendered pages |
| A4 PDF with selectable text for all three templates | Passed via Chromium print engine |
| Long professional resume with 12 extra projects | All 12 headings present in generated multi-page PDF |
| Flask login, registration, CRUD and security end-to-end | Not executed: Flask/Werkzeug unavailable; install and run test_app.py locally |
| Interactive Windows print dialog / physical printing | Requires local manual testing |

## Advantages

Easy data entry, free local use, reusable templates, persistent storage, live visual feedback, simple code and editable resume data.

## Limitations

The project does not include AI assistance, password recovery, email verification, cloud synchronization or production deployment. PDF export uses browser printing, and exact page breaks can vary with browser settings and long content. Users must save changes explicitly. A local SQLite file is not an encrypted storage vault.

## Future scope

Add password recovery, section ordering, additional templates, optional profile images, more automated tests, and deployment with HTTPS and production security. These features are not currently implemented.

## Conclusion

ResumeCraft demonstrates how HTML, CSS, JavaScript, Python, Flask and SQLite work together in a practical full-stack application. The two-table schema and shared resume renderer keep the code manageable for third-semester students while demonstrating database relationships, sessions, form validation and document printing.

## 25 viva questions and answers

1. **What is ResumeCraft?** A web application for creating, customizing, saving and printing resumes.
2. **Why use Flask?** It is a lightweight Python web framework with simple routing and templates.
3. **What is the frontend?** The HTML, CSS and JavaScript displayed and executed in the browser.
4. **What is the backend?** Python/Flask code that receives requests, validates data and communicates with SQLite.
5. **What is routing?** Connecting a URL path to a Python function, for example `/dashboard` to `dashboard()`.
6. **What is GET?** An HTTP method usually used to request or read information.
7. **What is POST?** An HTTP method used to submit information or request a state-changing action.
8. **What is SQLite?** A relational database engine that stores records in a local file without a separate database server.
9. **What is CRUD?** Create, Read, Update and Delete: the four basic record operations.
10. **Which SQL commands implement CRUD?** INSERT, SELECT, UPDATE and DELETE respectively.
11. **What is a primary key?** A column that uniquely identifies a record, such as `users.id`.
12. **What is a foreign key?** A column referencing a key in another table, such as `resumes.user_id`.
13. **What is the relationship between users and resumes?** One-to-many; a user may own many resumes.
14. **Why store resume data as JSON?** It keeps repeating information such as projects and education inside one structured text field rather than requiring many tables.
15. **What do json.dumps and json.loads do?** `dumps` converts a Python object to JSON text; `loads` converts JSON text back into a Python object.
16. **What is Jinja2?** Flask's template engine; it combines HTML with server-provided values, loops and conditions.
17. **What is DOM manipulation?** Using JavaScript to read and update webpage elements, including the resume preview.
18. **How does live preview work?** Input/change events call `updatePreview()`, which reads the form and invokes `renderResume()` to rebuild the preview.
19. **Why use textContent?** It inserts user input as text rather than interpreting it as executable HTML.
20. **What is a session?** A way to remember information across requests. Flask stores a signed session cookie containing the user ID and name in this project.
21. **Why hash passwords?** Hashing stores a one-way representation instead of the original password; verification compares the submitted password to the stored hash.
22. **How is SQL injection prevented?** User values are sent separately using question-mark placeholders in SQL queries.
23. **How are other users' resumes protected?** Every private route checks login and queries the resume by both its ID and the current user's ID.
24. **What is CSRF protection?** Each POST includes a random token matching the session token, which helps reject cross-site forged requests.
25. **How is PDF export implemented?** JavaScript calls `window.print()`, and print CSS hides editing controls and sets A4 margins. The user selects Save as PDF in the browser.
