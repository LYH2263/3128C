import subprocess
import sys

from flask import Blueprint, jsonify, request

bp = Blueprint('code', __name__)


@bp.route('/api/code/run', methods=['POST'])
def run_code():
    code = request.json.get('code', '')
    stdin_data = request.json.get('stdin', '')
    lang = request.json.get('lang', 'python')
    try:
        if lang == 'python':
            wrapper = (
                "import sys as _sys\n"
                "_stdin_lines = _sys.stdin.read().splitlines()\n"
                "_stdin_idx = [0]\n"
                "_orig_input = input\n"
                "def input(prompt=''):\n"
                "    if _stdin_idx[0] < len(_stdin_lines):\n"
                "        line = _stdin_lines[_stdin_idx[0]]\n"
                "        _stdin_idx[0] += 1\n"
                "        return line\n"
                "    return ''\n"
                "import builtins\n"
                "builtins.input = input\n"
            )
            result = subprocess.run(
                [sys.executable, '-c', wrapper + code],
                capture_output=True,
                text=True,
                timeout=10,
                input=stdin_data,
            )
        else:
            result = subprocess.run(
                ['bash', '-c', code],
                capture_output=True,
                text=True,
                timeout=10,
                input=stdin_data,
            )
        return jsonify({
            'stdout': result.stdout,
            'stderr': result.stderr,
            'returncode': result.returncode,
        })
    except subprocess.TimeoutExpired:
        return jsonify({'stdout': '', 'stderr': '执行超时（10秒限制）', 'returncode': -1})
    except Exception as e:
        return jsonify({'stdout': '', 'stderr': str(e), 'returncode': -1})
