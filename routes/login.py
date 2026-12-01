from flask import Blueprint
from flask_jwt_extended import create_access_token
from flask_pydantic import validate

from database import get_connection
from limiter import limiter
from models.usuarios import Usuarios
from pydantic_models.usuarios import UsuarioLogin


login_bp = Blueprint('login', __name__)


# POST /login -- devolve um token JWT se o email e a senha estiverem corretos
@login_bp.route('/', methods=['POST'])
@limiter.limit('5 per minute', error_message='Muitas tentativas de login. Tente novamente em 1 minuto.')
@validate()
def login(body: UsuarioLogin):
    model = Usuarios(get_connection().cursor())
    usuario = model.login(body.email, body.senha)

    if usuario is None:
        return { 'erro': 'Email ou senha inválidos' }, 401

    token = create_access_token(identity=body.email)
    return { 'token': token, 'nome': usuario[1] }
