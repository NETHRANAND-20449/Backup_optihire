#!/usr/bin/env python
"""Test server using Werkzeug directly without SocketIO"""
import os
from app import create_app

app = create_app(os.getenv('FLASK_ENV', 'development'))

if __name__ == '__main__':
    print(f"Template folder: {app.template_folder}")
    print(f"Template folder exists: {os.path.exists(app.template_folder)}")
    # Use Werkzeug development server directly
    app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=False)
