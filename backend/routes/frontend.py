from flask import Blueprint, send_from_directory
from config import DIST_DIR

bp = Blueprint('frontend', __name__)


@bp.route('/')
def index():
    return send_from_directory(DIST_DIR, 'index.html')


@bp.route('/<path:path>')
def spa_assets(path):
    return send_from_directory(DIST_DIR, path)
