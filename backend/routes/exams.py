import random
import uuid
from datetime import datetime

from flask import Blueprint, jsonify, request

from data_store import exam_results, exams

bp = Blueprint('exams', __name__)


@bp.route('/api/exams', methods=['GET'])
def list_exams():
    return jsonify(list(exams.values()))


@bp.route('/api/exams', methods=['POST'])
def create_exam():
    data = request.json
    eid = str(uuid.uuid4())[:8]
    exam = {
        'id': eid,
        'name': data.get('name', '未命名考试'),
        'paper_source': data.get('paper_source', '题库抽题'),
        'duration': data.get('duration', 120),
        'mode': data.get('mode', '在线考试'),
        'type': data.get('type', '正式考试'),
        'start_time': data.get('start_time', ''),
        'end_time': data.get('end_time', ''),
        'anti_cheat': data.get('anti_cheat', {
            'switch_limit': 3,
            'fullscreen': True,
            'copy_disabled': True,
            'camera': False,
        }),
        'answer_settings': data.get('answer_settings', {
            'show_result': False,
            'allow_debug': True,
            'auto_save': True,
        }),
        'grading_settings': data.get('grading_settings', {
            'auto_grade': True,
            'pass_score': 60,
        }),
        'questions': data.get('questions', []),
        'students': data.get('students', []),
        'admins': data.get('admins', []),
        'status': 'draft',
        'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
    }
    exams[eid] = exam
    exam_results[eid] = []
    return jsonify(exam)


@bp.route('/api/exams/<eid>', methods=['GET'])
def get_exam(eid):
    if eid in exams:
        return jsonify(exams[eid])
    return jsonify({'error': '未找到'}), 404


@bp.route('/api/exams/<eid>', methods=['PUT'])
def update_exam(eid):
    if eid not in exams:
        return jsonify({'error': '未找到'}), 404
    exams[eid].update(request.json)
    return jsonify(exams[eid])


@bp.route('/api/exams/<eid>', methods=['DELETE'])
def delete_exam(eid):
    if eid in exams:
        del exams[eid]
        return jsonify({'success': True})
    return jsonify({'error': '未找到'}), 404


@bp.route('/api/exams/<eid>/validate', methods=['POST'])
def validate_paper(eid):
    if eid not in exams:
        return jsonify({'error': '未找到'}), 404
    exam = exams[eid]
    issues = []
    if not exam['questions']:
        issues.append('试卷没有题目')
    if not exam['name']:
        issues.append('考试名称不能为空')
    if exam['duration'] <= 0:
        issues.append('考试时长必须大于0')
    return jsonify({
        'valid': len(issues) == 0,
        'issues': issues,
        'question_count': len(exam['questions']),
        'total_score': sum(q.get('score', 0) for q in exam['questions']),
    })


@bp.route('/api/exams/<eid>/sample', methods=['GET'])
def sample_paper(eid):
    if eid not in exams:
        return jsonify({'error': '未找到'}), 404
    exam = exams[eid]
    return jsonify({
        'exam_name': exam['name'],
        'duration': exam['duration'],
        'questions': exam['questions'],
        'total_score': sum(q.get('score', 0) for q in exam['questions']),
    })


@bp.route('/api/exams/<eid>/students', methods=['POST'])
def add_students(eid):
    if eid not in exams:
        return jsonify({'error': '未找到'}), 404
    students = request.json.get('students', [])
    admins = request.json.get('admins', [])
    if students:
        exams[eid]['students'].extend(students)
    if admins:
        exams[eid]['admins'].extend(admins)
    return jsonify({'students': exams[eid]['students'], 'admins': exams[eid]['admins']})


@bp.route('/api/exams/<eid>/monitor', methods=['GET'])
def monitor_exam(eid):
    if eid not in exams:
        return jsonify({'error': '未找到'}), 404
    exam = exams[eid]
    students_status = []
    for s in exam.get('students', []):
        students_status.append({
            'name': s.get('name', ''),
            'status': random.choice(['答题中', '已交卷', '未开始']),
            'progress': random.randint(0, 100),
            'switch_count': random.randint(0, 5),
            'ip': f'192.168.1.{random.randint(1, 254)}',
        })
    return jsonify({
        'exam_name': exam['name'],
        'status': exam['status'],
        'total_students': len(exam['students']),
        'online': random.randint(0, len(exam['students'])),
        'students': students_status,
    })


@bp.route('/api/exams/<eid>/results', methods=['GET'])
def exam_results_api(eid):
    if eid not in exams:
        return jsonify({'error': '未找到'}), 404
    exam = exams[eid]
    results = []
    for s in exam.get('students', []):
        score = random.randint(30, 100)
        results.append({
            'name': s.get('name', ''),
            'score': score,
            'rank': 0,
            'status': '已批阅' if random.random() > 0.3 else '待批阅',
            'submit_time': '2024-01-15 10:30:00',
        })
    results.sort(key=lambda x: -x['score'])
    for i, r in enumerate(results):
        r['rank'] = i + 1
    avg = sum(r['score'] for r in results) / max(len(results), 1)
    return jsonify({
        'results': results,
        'stats': {
            'avg': round(avg, 1),
            'max': max((r['score'] for r in results), default=0),
            'min': min((r['score'] for r in results), default=0),
            'pass_rate': round(sum(1 for r in results if r['score'] >= 60) / max(len(results), 1) * 100, 1),
            'total': len(results),
        },
    })


@bp.route('/api/exams/<eid>/grade', methods=['POST'])
def manual_grade(eid):
    if eid not in exams:
        return jsonify({'error': '未找到'}), 404
    data = request.json
    return jsonify({
        'success': True,
        'student': data.get('student', ''),
        'question_id': data.get('question_id', ''),
        'score': data.get('score', 0),
        'comment': data.get('comment', ''),
    })


@bp.route('/api/exams/<eid>/analysis', methods=['GET'])
def question_analysis(eid):
    if eid not in exams:
        return jsonify({'error': '未找到'}), 404
    exam = exams[eid]
    analysis = []
    for i, q in enumerate(exam.get('questions', [])):
        analysis.append({
            'question_id': i + 1,
            'title': q.get('title', f'题目{i + 1}'),
            'correct_rate': round(random.uniform(0.3, 0.95), 2),
            'avg_score': round(random.uniform(3, 10), 1),
            'max_score': q.get('score', 10),
            'discrimination': round(random.uniform(0.1, 0.8), 2),
            'difficulty': round(random.uniform(0.2, 0.9), 2),
        })
    return jsonify({'analysis': analysis, 'exam_name': exam['name']})


@bp.route('/api/exams/<eid>/export', methods=['GET'])
def export_results(eid):
    if eid not in exams:
        return jsonify({'error': '未找到'}), 404
    exam = exams[eid]
    csv_lines = ['姓名,分数,排名,状态,提交时间']
    for i, s in enumerate(exam.get('students', [])):
        score = random.randint(30, 100)
        csv_lines.append(f"{s.get('name', '')},{score},{i + 1},已批阅,2024-01-15 10:30:00")
    return jsonify({'csv': '\n'.join(csv_lines), 'filename': f"{exam['name']}_成绩.csv"})
