"""Test creating Flask app without going through run.py"""
import os
import sys
sys.path.insert(0, os.path.dirname(__file__))

from flask import Flask, render_template
import os

app = Flask(__name__, 
            template_folder=os.path.join(os.path.dirname(__file__), 'app', 'templates'),
            static_folder=os.path.join(os.path.dirname(__file__), 'app', 'static'))

@app.route('/test')
def test_page():
    return render_template('index.html', jobs=[])

if __name__ == '__main__':
    print(f"Template folder: {app.template_folder}")
    print(f"Template folder exists: {os.path.exists(app.template_folder)}")
    app.run(debug=False, host='0.0.0.0', port=5000)
