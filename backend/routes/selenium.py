from flask import Blueprint, jsonify
from data_store import selenium_data

bp = Blueprint('selenium', __name__)


@bp.route('/api/selenium')
def get_selenium():
    return jsonify(selenium_data)
