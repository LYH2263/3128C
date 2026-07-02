from flask import Blueprint, jsonify
from data_store import exercises, questions, projects, selenium_data, exams

bp = Blueprint('stats', __name__)


@bp.route('/api/stats')
def get_stats():
    return jsonify({
        'exercises': {
            'total': len(exercises),
            'programming': sum(1 for e in exercises if e['type'] == 'programming'),
            'choice': sum(1 for e in exercises if e['type'] == 'choice'),
        },
        'questions': {
            'total': len(questions),
            'subjective': sum(1 for q in questions if q['type'] in ('short_answer', 'fill_table')),
            'objective': sum(1 for q in questions if q['type'] not in ('short_answer', 'fill_table')),
        },
        'projects': {
            'practice': len(projects['practice']),
            'course_design': len(projects['course_design']),
        },
        'selenium': {
            'chapters': len(selenium_data['syllabus']),
            'videos': len(selenium_data['videos']),
        },
        'exams': len(exams),
    })
