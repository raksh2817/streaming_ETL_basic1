#!/usr/bin/env python3
"""
Script to run the Flask dashboard
"""
from dashboard.app import app
import config

if __name__ == '__main__':
    print(f"Starting Flask dashboard on http://{config.FLASK_HOST}:{config.FLASK_PORT}")
    app.run(host=config.FLASK_HOST, port=config.FLASK_PORT, debug=config.FLASK_DEBUG)

