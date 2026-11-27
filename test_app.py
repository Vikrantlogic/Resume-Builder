"""Run with python -m unittest -v after installing requirements."""
import json
import tempfile
import unittest
from pathlib import Path

import database
from app import app


class ResumeCraftTests(unittest.TestCase):
    def setUp(self):
        # Each test gets a fresh database, separate from real resumes.
        self.folder = tempfile.TemporaryDirectory()
        self.original = database.DATABASE
        database.DATABASE = Path(self.folder.name) / 'test.db'
        database.init_db()
        app.config['TESTING'] = True
        self.client = app.test_client()

    def tearDown(self):
        database.DATABASE = self.original
        self.folder.cleanup()

    def post(self, url, fields=None):
        with self.client.session_transaction() as session:
            token = session.get('csrf')
        if not token:
            self.client.get('/')
            with self.client.session_transaction() as session:
                token = session['csrf']
        return self.client.post(url, data={'csrf_token': token, **(fields or {})})

    def register(self, email='demo@example.com'):
        return self.post('/register', {'name': 'Demo Student', 'email': email,
                                      'password': 'password123', 'confirm': 'password123'})

    def login(self, email='demo@example.com'):
        return self.post('/login', {'email': email, 'password': 'password123'})

    def resume_fields(self, title='My Resume'):
        return {'title': title, 'template': 'modern', 'color': '#244e91', 'font_size': '12',
                'resume_data': json.dumps({'name': 'Demo Student', 'education': [{'school': 'College'}]})}

    def test_registration_login_logout(self):
        self.assertEqual(self.register().status_code, 302)
        self.assertIn(b'already registered', self.register().data)
        self.assertIn(b'Incorrect', self.post('/login', {'email': 'demo@example.com', 'password': 'wrong'}).data)
        self.assertEqual(self.login().status_code, 302)
        self.assertIn(b'Demo Student', self.client.get('/dashboard').data)
        db = database.connect()
        self.assertNotEqual(db.execute('SELECT password FROM users').fetchone()[0], 'password123')
        db.close()
        self.assertEqual(self.post('/logout').status_code, 302)
        self.assertEqual(self.client.get('/dashboard').status_code, 302)

    def test_crud(self):
        self.register()
        self.login()
        response = self.post('/resume/new', self.resume_fields())
        self.assertEqual(response.status_code, 302)
        self.assertIn('/resume/1/edit', response.location)
        self.assertIn(b'My Resume', self.client.get('/dashboard').data)
        self.assertEqual(self.client.get('/resume/1').status_code, 200)
        self.assertEqual(self.post('/resume/1/edit', self.resume_fields('Updated')).status_code, 302)
        self.assertIn(b'Updated', self.client.get('/resume/1').data)
        self.assertEqual(self.post('/resume/1/delete').status_code, 302)
        self.assertEqual(self.client.get('/resume/1').status_code, 404)

    def test_ownership_and_csrf(self):
        self.register()
        self.login()
        self.post('/resume/new', self.resume_fields())
        self.assertEqual(self.client.post('/resume/1/delete').status_code, 400)
        self.post('/logout')
        self.register('other@example.com')
        self.login('other@example.com')
        self.assertEqual(self.client.get('/resume/1').status_code, 404)
        self.assertEqual(self.post('/resume/1/edit', self.resume_fields()).status_code, 404)
        self.assertEqual(self.post('/resume/1/delete').status_code, 404)

    def test_invalid_resume(self):
        self.register()
        self.login()
        fields = self.resume_fields()
        fields['color'] = 'not-a-color'
        self.assertEqual(self.post('/resume/new', fields).status_code, 400)
        self.assertIn(b'No resumes yet', self.client.get('/dashboard').data)


if __name__ == '__main__':
    unittest.main()
