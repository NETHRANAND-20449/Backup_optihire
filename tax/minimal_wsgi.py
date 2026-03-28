import os
from flask import Flask, render_template

# Create a completely minimal Flask app without any extensions from the project
app = Flask(__name__,
           template_folder=os.path.join(os.path.dirname(__file__), 'app', 'templates'),
           static_folder=os.path.join(os.path.dirname(__file__), 'app', 'static'))

@app.route('/test')
def test():
    return render_template('index.html', jobs=[])

@app.route('/')
def hello():
    return "Hello World!"

if __name__ == '__main__':
    print(f"Template folder: {app.template_folder}")
    app.run(debug=False, host='0.0.0.0', port=5000)
