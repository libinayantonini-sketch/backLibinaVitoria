import os

from flask import Flask, render_template, url_for
from flask_jwt_extended import JWTManager
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from werkzeug.exceptions import HTTPException

from database import close_connection
from routes.filmes import filmes_bp
from routes.login import login_bp
from routes.usuarios import usuarios_bp


app = Flask(__name__)
app.url_map.strict_slashes = False
app.json.ensure_ascii = False
app.json.sort_keys = False
app.teardown_appcontext(close_connection)

# chave usada para assinar os tokens JWT
app.config['JWT_SECRET_KEY'] = os.environ.get('JWT_SECRET_KEY', 'super secreta')
jwt = JWTManager(app)

# limita a quantidade de requisicoes por IP (evita forca bruta no login)
limiter = Limiter(
    get_remote_address,
    app=app,
    default_limits=["200 per day", "50 per hour"]
)

# Indica onde fica a rota lógica e quando ela é acessada (prefix)

app.register_blueprint(filmes_bp, url_prefix='/filmes')
app.register_blueprint(usuarios_bp, url_prefix='/usuarios')
app.register_blueprint(login_bp, url_prefix='/login')


# devolve os erros HTTP (404, 405, 429...) em JSON
@app.errorhandler(HTTPException)
def handle_exception(e):
    return { 'erro': e.description }, e.code


@app.route('/')
def index():
    filmes_url = url_for('filmes.busca_filmes')
    usuarios_url = url_for('usuarios.busca_usuarios')
    js_url = url_for('static', filename='main.js')
    return render_template('index.html', filmes_url=filmes_url,
                           usuarios_url=usuarios_url, js_url=js_url)


if __name__ == '__main__':
    app.run(debug=True, port=3000, host='0.0.0.0')
