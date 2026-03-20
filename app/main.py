from flask import Flask
from app.contacts import contacts
from app.db import mysql
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# 👇 ESTO FALTABA
app.secret_key = "supersecretkey123"

# CONFIG MYSQL
app.config['MYSQL_USER'] = os.getenv('MYSQL_USER')
app.config['MYSQL_PASSWORD'] = os.getenv('MYSQL_PASSWORD')
app.config['MYSQL_HOST'] = os.getenv('MYSQL_HOST')
app.config['MYSQL_DB'] = os.getenv('MYSQL_DB')
app.config['MYSQL_PORT'] = int(os.getenv('MYSQL_PORT', 3306))
app.config['MYSQL_CURSORCLASS'] = 'DictCursor'

# INICIALIZAR MYSQL
mysql.init_app(app)

# RUTAS
app.register_blueprint(contacts)