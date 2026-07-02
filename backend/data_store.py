import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'data')


def load(name):
    with open(os.path.join(DATA_DIR, name), encoding='utf-8') as f:
        return json.load(f)


exercises = load('exercises.json')
questions = load('questions.json')
projects = load('projects.json')
selenium_data = load('selenium.json')

exams = {}
exam_results = {}
