from flask import Blueprint, jsonify
from data_store import projects

bp = Blueprint('projects', __name__)


@bp.route('/api/projects')
def get_projects():
    return jsonify(projects)


@bp.route('/api/projects/<int:pid>')
def get_project(pid):
    for p in projects['practice'] + projects['course_design']:
        if p['id'] == pid:
            return jsonify(p)
    return jsonify({'error': '未找到'}), 404
