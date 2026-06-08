from flask import Flask

def create_app():
    app = Flask(__name__)

    with app.app_context():
        from . import routes  # noqa: F401

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=8000)