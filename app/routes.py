from flask import current_app as app

@app.route('/')
def home():
    return 'Hello World'

@app.route('/health')
def health():
    return '', 200
