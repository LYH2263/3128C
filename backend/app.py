import os

from flask import Flask
from flask_cors import CORS

from config import DIST_DIR, STATIC_DIR
from routes import code, exams, exercises, frontend, projects, questions, selenium, stats


def create_app():
    app = Flask(__name__, static_folder=STATIC_DIR, static_url_path='')
    CORS(app)

    for module in (stats, exercises, projects, questions, selenium, code, exams):
        app.register_blueprint(module.bp)

    if os.path.isdir(DIST_DIR):
        app.register_blueprint(frontend.bp)

    return app


app = create_app()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3128, debug=True)
