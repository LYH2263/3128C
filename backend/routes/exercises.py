from flask import Blueprint, jsonify, request
from data_store import exercises

bp = Blueprint('exercises', __name__)


@bp.route('/api/exercises')
def get_exercises():
    cat = request.args.get('category', '')
    typ = request.args.get('type', '')
    diff = request.args.get('difficulty', '')
    kw = request.args.get('keyword', '')
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 20))
    filtered = exercises
    if cat:
        filtered = [e for e in filtered if e['category'] == cat]
    if typ:
        filtered = [e for e in filtered if e['type'] == typ]
    if diff:
        filtered = [e for e in filtered if e['difficulty'] == diff]
    if kw:
        filtered = [e for e in filtered if kw in e['title'] or kw in e.get('description', '')]
    total = len(filtered)
    start = (page - 1) * size
    cats = sorted(set(e['category'] for e in exercises))
    return jsonify({
        'data': filtered[start:start + size],
        'total': total,
        'categories': cats,
        'stats': {
            'total': len(exercises),
            'programming': sum(1 for e in exercises if e['type'] == 'programming'),
            'choice': sum(1 for e in exercises if e['type'] == 'choice'),
        },
    })


@bp.route('/api/exercises/<int:eid>')
def get_exercise(eid):
    for e in exercises:
        if e['id'] == eid:
            return jsonify(e)
    return jsonify({'error': '未找到'}), 404
