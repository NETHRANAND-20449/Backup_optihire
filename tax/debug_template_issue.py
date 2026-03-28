import os
from flask import Flask, render_template

# Create minimal Flask app
app = Flask(__name__,
           template_folder=os.path.join(os.path.dirname(__file__), 'app', 'templates'),
           static_folder=os.path.join(os.path.dirname(__file__), 'app', 'static'))

# Add a before_request hook to debug
@app.before_request
def debug_template_env():
    print(f"[DEBUG] Jinja loader: {app.jinja_env.loader}")
    print(f"[DEBUG] Jinja loader searchpath: {app.jinja_env.loader.searchpath if hasattr(app.jinja_env.loader, 'searchpath') else 'N/A'}")
    print(f"[DEBUG] App template folder: {app.template_folder}")

@app.route('/test')
def test():
    return render_template('index.html', jobs=[])

if __name__ == '__main__':
    print(f"Initial app.template_folder: {app.template_folder}")
    print(f"Initial jinja_env.loader: {app.jinja_env.loader}")
    print(f"Initial loader searchpath: {app.jinja_env.loader.searchpath if hasattr(app.jinja_env.loader, 'searchpath') else 'N/A'}")
    app.run(debug=False, host='127.0.0.1', port=5000)
