from flask import Blueprint, jsonify, request
from data_store import questions

bp = Blueprint('questions', __name__)

TYPE_MAP = {
    'single_choice': '单选题',
    'multiple_choice': '多选题',
    'true_false': '判断题',
    'matching': '匹配题',
    'short_answer': '简答题',
    'fill_table': '填表题',
}


@bp.route('/api/questions')
def get_questions():
    cat = request.args.get('category', '')
    typ = request.args.get('type', '')
    kw = request.args.get('keyword', '')
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 20))
    filtered = questions
    if cat:
        filtered = [q for q in filtered if q['category'] == cat]
    if typ:
        filtered = [q for q in filtered if q['type'] == typ]
    if kw:
        filtered = [q for q in filtered if kw in q['question']]
    total = len(filtered)
    start = (page - 1) * size
    cats = sorted(set(q['category'] for q in questions))
    types = sorted(set(q['type'] for q in questions))
    return jsonify({
        'data': filtered[start:start + size],
        'total': total,
        'categories': cats,
        'types': [(t, TYPE_MAP.get(t, t)) for t in types],
        'stats': {
            'total': len(questions),
            'subjective': sum(1 for q in questions if q['type'] in ('short_answer', 'fill_table')),
            'objective': sum(1 for q in questions if q['type'] not in ('short_answer', 'fill_table')),
        },
    })


@bp.route('/api/questions/<int:qid>')
def get_question(qid):
    for q in questions:
        if q['id'] == qid:
            return jsonify(q)
    return jsonify({'error': '未找到'}), 404
