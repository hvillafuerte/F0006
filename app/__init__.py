import os
from flask import Flask

def create_app(test_config=None):

    app = Flask(__name__, instance_relative_config=True)
    
    app.config.from_mapping(
        SECRET_KEY='dev',
        DATABASE=os.path.join(app.instance_path, 'db.sqlite')
    )

    if test_config is None:
        # Cargar config real (instance/config.py)
        app.config.from_pyfile('config.py', silent=True)
    else:
        # Cargar configuración de tests
        app.config.from_mapping(test_config)

    # Crear instancia si no existe
    try:
        os.makedirs(app.instance_path)
    except OSError:
        pass

    @app.route('/')
    def index():
        return '<h1> . </h1>'

    return app