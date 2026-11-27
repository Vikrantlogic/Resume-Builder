// Fields in the repeatable form sections. Each entry is an object.
const groups = {
    education: {school: 'School / college', degree: 'Degree / qualification', year: 'Passing year', grade: 'Percentage / CGPA'},
    projects: {name: 'Project name', description: 'Description', technologies: 'Technologies used'},
    experience: {company: 'Company', position: 'Job position', duration: 'Duration', description: 'Description'},
    certifications: {name: 'Certificate name', issuer: 'Issuing organization'}
};

// Fictional information for classroom demonstrations and template previews.
const sample = {
    name: 'Aarav Sharma', email: 'aarav@example.com', phone: '+91 00000 00000',
    location: 'Jaipur, India', linkedin: 'linkedin.com/in/sample', github: 'github.com/sample',
    objective: 'BCA student interested in web development and solving practical problems through technology. Looking for opportunities to apply my programming skills.',
    education: [{school: 'Example College', degree: 'Bachelor of Computer Applications', year: '2028', grade: '8.2 CGPA'}],
    technical: 'Python, HTML, CSS, JavaScript, SQLite', soft: 'Teamwork, Problem solving',
    projects: [{name: 'Student Expense Tracker', description: 'Built a web application to record and organize daily expenses.', technologies: 'Python, Flask, SQLite'}],
    experience: [], certifications: [{name: 'Introduction to Python', issuer: 'Example Learning Institute'}],
    languages: 'English, Hindi'
};

// Create elements safely: user content is text, never executable HTML.
function element(tag, text = '', className = '') {
    const node = document.createElement(tag);
    node.textContent = text;
    node.className = className;
    return node;
}

function addText(parent, tag, value, className = '') {
    if (value) parent.appendChild(element(tag, value, className));
}

function section(parent, title) {
    const box = element('section', '', 'cv-section');
    box.appendChild(element('h2', title));
    parent.appendChild(box);
    return box;
}

function textSection(parent, title, value) {
    if (value) addText(section(parent, title), 'p', value);
}

function joined(values) {
    return values.filter(Boolean).join(' · ');
}

function entries(parent, title, rows, heading, details, extra) {
    if (!rows || !rows.length) return;
    const box = section(parent, title);
    for (const row of rows) {
        const item = element('div', '', 'cv-entry');
        addText(item, 'h3', row[heading]);
        addText(item, 'p', joined(details.map(key => row[key])), 'cv-meta');
        if (extra) addText(item, 'p', row[extra]);
        box.appendChild(item);
    }
}

// All three templates share this renderer. CSS changes the visual layout.
function renderResume(paper, data, settings) {
    paper.className = 'resume-paper ' + settings.template;
    paper.style.setProperty('--accent', settings.color);
    paper.style.setProperty('--cv-size', settings.font_size + 'pt');
    paper.replaceChildren();
    const header = element('header', '', 'cv-header');
    addText(header, 'h1', data.name || 'Your Name');
    addText(header, 'p', joined([data.email, data.phone, data.location]), 'cv-contact');
    addText(header, 'p', joined([data.linkedin, data.github]), 'cv-contact');
    paper.appendChild(header);
    const body = element('div', '', 'cv-body');
    const primary = element('div', '', 'cv-primary');
    const side = element('div', '', 'cv-side');
    body.append(primary, side);
    paper.appendChild(body);
    textSection(primary, 'Career Objective', data.objective);
    entries(primary, 'Education', data.education, 'degree', ['school', 'year', 'grade']);
    // The professional design uses a sidebar; the other designs use one column.
    const skillsParent = settings.template === 'professional' ? side : primary;
    if (data.technical || data.soft) {
        const skills = section(skillsParent, 'Skills');
        addText(skills, 'p', data.technical ? 'Technical: ' + data.technical : '');
        addText(skills, 'p', data.soft ? 'Soft: ' + data.soft : '');
    }
    entries(primary, 'Projects', data.projects, 'name', ['technologies'], 'description');
    entries(primary, 'Work Experience', data.experience, 'position', ['company', 'duration'], 'description');
    entries(skillsParent, 'Certifications', data.certifications, 'name', ['issuer']);
    textSection(skillsParent, 'Languages', data.languages);
    if (!side.children.length) side.remove();
}

const form = document.getElementById('resume-form');
const preview = document.getElementById('resume-preview');

function addRow(group, values = {}) {
    const container = document.getElementById(group + '-rows');
    if (container.children.length >= 20) {
        alert('You can add up to 20 entries per section.');
        return;
    }
    const row = element('div', '', 'repeat-row');
    const fields = element('div', '', 'field-grid');
    for (const key in groups[group]) {
        const label = element('label', groups[group][key]);
        const input = document.createElement(key === 'description' ? 'textarea' : 'input');
        input.dataset.key = key;
        input.maxLength = 3000;
        input.value = values[key] || '';
        label.appendChild(input);
        fields.appendChild(label);
    }
    const remove = element('button', 'Remove entry', 'remove-row');
    remove.type = 'button';
    remove.addEventListener('click', function () {
        row.remove();
        updatePreview();
    });
    row.append(fields, remove);
    container.appendChild(row);
}

// Read the form into a JavaScript object, including every repeatable entry.
function readData() {
    const data = {};
    for (const input of form.querySelectorAll('[data-field]')) {
        data[input.dataset.field] = input.value.trim();
    }
    for (const group in groups) {
        data[group] = [];
        const container = document.getElementById(group + '-rows');
        for (const row of container.children) {
            const entry = {};
            for (const input of row.querySelectorAll('[data-key]')) {
                entry[input.dataset.key] = input.value.trim();
            }
            if (Object.values(entry).some(Boolean)) data[group].push(entry);
        }
    }
    return data;
}

function fillForm(data) {
    for (const input of form.querySelectorAll('[data-field]')) {
        input.value = data[input.dataset.field] || '';
    }
    for (const group in groups) {
        document.getElementById(group + '-rows').replaceChildren();
        for (const entry of data[group] || []) addRow(group, entry);
        if ((!data[group] || !data[group].length) && (group === 'education' || group === 'projects')) addRow(group);
    }
    updatePreview();
}

function updatePreview() {
    const settings = {
        template: document.getElementById('template').value,
        color: document.getElementById('color').value,
        font_size: document.getElementById('font-size').value
    };
    const data = readData();
    renderResume(preview, data, settings);
    // Hidden field sends the entire resume in a normal HTML POST request.
    document.getElementById('resume-data').value = JSON.stringify(data);
}

if (form) {
    const initialData = JSON.parse(document.getElementById('initial-data').textContent);
    fillForm(initialData);
    form.addEventListener('input', updatePreview);
    form.addEventListener('change', updatePreview);
    // Use each template's default colour unless the user chose a custom one.
    document.getElementById('template').addEventListener('change', function () {
        const color = document.getElementById('color');
        if (color.value === '#202630' || color.value === '#244e91') {
            color.value = this.value === 'classic' ? '#202630' : '#244e91';
        }
        updatePreview();
    });
    form.addEventListener('submit', updatePreview);
    for (const button of document.querySelectorAll('.add-row')) {
        button.addEventListener('click', function () { addRow(button.dataset.group); });
    }
    document.getElementById('sample-button').addEventListener('click', function () {
        if (confirm('Replace the current resume information with fictional sample data?')) fillForm(sample);
    });
} else if (preview) {
    const data = JSON.parse(document.getElementById('initial-data').textContent);
    const settings = JSON.parse(document.getElementById('saved-settings').textContent);
    renderResume(preview, data, settings);
}

// The same renderer makes homepage and gallery sample thumbnails.
for (const thumbnail of document.querySelectorAll('[data-sample]')) {
    const paper = element('article');
    renderResume(paper, sample, {template: thumbnail.dataset.sample, color: thumbnail.dataset.sample === 'classic' ? '#202630' : '#244e91', font_size: 12});
    thumbnail.appendChild(paper);
}

for (const button of document.querySelectorAll('.print-button')) {
    button.addEventListener('click', function () { window.print(); });
}
for (const target of document.querySelectorAll('[data-confirm]')) {
    target.addEventListener('submit', function (event) {
        if (!confirm(target.dataset.confirm)) event.preventDefault();
    });
}
