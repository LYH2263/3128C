import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, '..', 'frontend')
DIST_DIR = os.path.join(FRONTEND_DIR, 'dist')
STATIC_DIR = DIST_DIR if os.path.isdir(DIST_DIR) else os.path.join(FRONTEND_DIR, 'static')
