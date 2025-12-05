import sqlite3
from datetime import datetime
from werkzeug.security import generate_password_hash

import click
from flask import current_app, g 


## Funcion para iniciar conexión a una bd
def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(
            current_app.config['DATABASE'],
            detect_types=sqlite3.PARSE_DECLTYPES
        )
        g.db.row_factory = sqlite3.Row
    return g.db

## Funcion cerrar conexion con bd
def close_db(e=None):
    db = g.pop('db',None)

    if db is not None:
        db.close()

## Funcion para crear un esquema en la base de datos
def init_db():
    db = get_db() ## abrimos conexion a la bd

    # Leemos el schema y ejecutamos las sentencias de su interior para crear las tablas
    with current_app.open_resource('schema.sql') as f:
        db.executescript(f.read().decode('utf-8'))

    ## Creacion de usuarios para inicair el uso de la apliccion
    # Inserta el usuario Admin con contraseña hasheada
    # db.execute(
    #     "INSERT INTO user (username, password, id_rol) VALUES (?, ?, ?)",
    #     ("Admin", generate_password_hash("admin"), 1)
    # )
    # db.execute(
    #     "INSERT INTO user (username, password, id_rol) VALUES (?, ?, ?)",
    #     ("usuario", generate_password_hash("usuario"), 3)
    # )

    # db.commit()

## Configuracion para inicializar la creacion de la base de datos por linea de comandos y ver un mensaje de ejecucion de la misma.
@click.command('init-db')
def init_db_command():
    ## es un mensaje en linea de comandos cuando se ejecute la funcion init_db
    init_db()
    click.echo('Base de datos iniciada..')

sqlite3.register_converter(
    "timestamp", lambda v: datetime.fromisoformat(v.decode())  ## interpreta los valores fecha y hora de la bd
)

## Esta funcion registra las funciones anteriores enla fabrica de applicacion para que sean tomadas en cuenta.
def init_app(app):
    app.teardown_appcontext(close_db) ## indica a Flask que llame a esa funcion despues de devolver la respuesta.
    app.cli.add_command(init_db_command) ## añade un comando que puede ser llamado por el comando flask en la linea de comandos. flask --app flaskr init-db
