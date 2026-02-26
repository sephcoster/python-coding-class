"""Flask web server for Python Coding Class."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from flask import Flask, jsonify, request, send_from_directory, session
import utils.db as db
from utils.runner import run_code, check_output_contains, check_code_contains

from lessons.lesson01 import Lesson01
from lessons.lesson02 import Lesson02
from lessons.lesson03 import Lesson03
from lessons.lesson04 import Lesson04
from lessons.lesson05 import Lesson05
from lessons.lesson06 import Lesson06
from lessons.lesson07 import Lesson07
from lessons.lesson08 import Lesson08
from lessons.lesson09 import Lesson09
from lessons.lesson10 import Lesson10

LESSONS = [
    Lesson01(), Lesson02(), Lesson03(), Lesson04(), Lesson05(),
    Lesson06(), Lesson07(), Lesson08(), Lesson09(), Lesson10(),
]

app = Flask(__name__, static_folder='static')
app.secret_key = 'coding-class-local-app'


def _pid():
    """Return the current profile_id from the session, or None."""
    return session.get('profile_id')


# ── Static files ─────────────────────────────────────────────────────────

@app.route('/')
def index():
    return send_from_directory('static', 'index.html')


@app.route('/static/<path:path>')
def static_files(path):
    return send_from_directory('static', path)


# ── Profiles ──────────────────────────────────────────────────────────────

@app.route('/api/profiles', methods=['GET'])
def list_profiles():
    return jsonify(db.get_all_profiles())


@app.route('/api/profiles', methods=['POST'])
def create_profile():
    data = request.get_json()
    name = (data.get('name') or '').strip()
    if not name:
        return jsonify({'error': 'Name is required'}), 400
    pid = db.create_profile(name)
    session['profile_id'] = pid
    return jsonify({'id': pid, 'name': name})


@app.route('/api/profiles/<int:pid>', methods=['DELETE'])
def delete_profile(pid):
    db.delete_profile(pid)
    if session.get('profile_id') == pid:
        session.pop('profile_id', None)
    return jsonify({'ok': True})


@app.route('/api/session', methods=['POST'])
def set_session():
    data = request.get_json()
    pid = data.get('profile_id')
    profile = db.get_profile(pid) if pid else None
    if not profile:
        return jsonify({'error': 'Profile not found'}), 404
    session['profile_id'] = pid
    return jsonify({'ok': True, 'id': pid, 'name': profile['name']})


# ── Current user ──────────────────────────────────────────────────────────

@app.route('/api/profile', methods=['GET'])
def get_profile():
    pid = _pid()
    if not pid:
        return jsonify({'name': None, 'hasProfile': False})
    profile = db.get_profile(pid)
    if not profile:
        session.pop('profile_id', None)
        return jsonify({'name': None, 'hasProfile': False})
    return jsonify({'id': pid, 'name': profile['name'], 'hasProfile': True})


@app.route('/api/profile', methods=['POST'])
def update_profile():
    """Update the current user's name."""
    pid = _pid()
    if not pid:
        return jsonify({'error': 'No active session'}), 401
    data = request.get_json()
    name = (data.get('name') or '').strip()
    if not name:
        return jsonify({'error': 'Name is required'}), 400
    db.update_name(pid, name)
    return jsonify({'ok': True, 'name': name})


# ── Lessons ───────────────────────────────────────────────────────────────

@app.route('/api/lessons', methods=['GET'])
def get_lessons():
    pid = _pid()
    completed = set(db.get_completed(pid)) if pid else set()
    result = [
        {
            'number': lesson.number,
            'title': lesson.title,
            'completed': lesson.number in completed,
        }
        for lesson in LESSONS
    ]
    return jsonify(result)


@app.route('/api/lessons/<int:n>', methods=['GET'])
def get_lesson(n):
    lesson = next((l for l in LESSONS if l.number == n), None)
    if not lesson:
        return jsonify({'error': 'Not found'}), 404
    return jsonify({
        'number': lesson.number,
        'title': lesson.title,
        'tagline': lesson.tagline,
        'objectives': lesson.objectives,
        'sections': lesson.sections(),
        'exercises': [ex.to_dict() for ex in lesson.exercises],
    })


@app.route('/api/lessons/<int:n>/complete', methods=['POST'])
def complete_lesson(n):
    pid = _pid()
    if not pid:
        return jsonify({'error': 'No active session'}), 401
    lesson = next((l for l in LESSONS if l.number == n), None)
    if lesson:
        db.mark_completed(pid, n, lesson.title)
    return jsonify({'ok': True})


# ── Reset ─────────────────────────────────────────────────────────────────

@app.route('/api/reset', methods=['POST'])
def reset():
    pid = _pid()
    if pid:
        db.reset_progress(pid)
    return jsonify({'ok': True})


# ── Code runner ───────────────────────────────────────────────────────────

@app.route('/api/run', methods=['POST'])
def run():
    data = request.get_json()
    code = data.get('code', '')
    mock_inputs = data.get('mock_inputs', [])
    check_output = data.get('check_output_contains', [])
    check_code = data.get('check_code_contains', [])
    run_only = data.get('run_only', False)

    result = run_code(code, mock_inputs=mock_inputs)

    response = {
        'output': result.output,
        'error': result.error,
        'success': result.success,
        'check_passed': False,
        'check_message': '',
    }

    if run_only:
        response['check_passed'] = result.success
        response['check_message'] = 'It runs! Nice work.' if result.success else result.error
    elif check_code:
        ok, msg = check_code_contains(code, check_code)
        if not ok:
            response['check_passed'] = False
            response['check_message'] = msg
        elif check_output:
            ok, msg = check_output_contains(result, check_output)
            response['check_passed'] = ok
            response['check_message'] = msg
        else:
            response['check_passed'] = result.success
            response['check_message'] = 'Looks great!' if result.success else result.error
    elif check_output:
        ok, msg = check_output_contains(result, check_output)
        response['check_passed'] = ok
        response['check_message'] = msg
    else:
        response['check_passed'] = result.success
        response['check_message'] = 'It runs!' if result.success else result.error

    return jsonify(response)


# ── Entry point ───────────────────────────────────────────────────────────

if __name__ == '__main__':
    db.init()
    print('  🐍 Python Coding Class')
    print('  Starting at http://localhost:5000')
    print('  Press Ctrl+C to stop\n')
    app.run(debug=False, port=5000, host='127.0.0.1')
