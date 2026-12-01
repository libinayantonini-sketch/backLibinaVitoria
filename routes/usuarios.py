from flask import Blueprint, request
from flask_pydantic import validate

from database import get_connection
from limiter import limiter
from models.filmes import Filmes
from models.usuarios import Usuarios
from pydantic_models.usuarios import UsuarioCreate


usuarios_bp = Blueprint('usuarios', __name__)


# GET /usuarios?nome=ana
@usuarios_bp.route('/', methods=['GET'])
def busca_usuarios():
    nome = request.args.get('nome', '').strip()
    if nome == '':
        return { 'erro': 'Informe o parâmetro nome' }, 400

    cursor = get_connection().cursor()
    usuarios = Usuarios(cursor).search(nome)

    filmes = Filmes(cursor)
    for usuario in usuarios:
        usuario['favoritos'] = filmes.select_favoritos(usuario['id'])

    return { 'usuarios': usuarios }


# POST /usuarios -- cadastra um novo usuario
@usuarios_bp.route('/', methods=['POST'])
@limiter.limit('3 per minute', error_message='Muitos cadastros seguidos. Tente novamente em 1 minuto.')
@validate()
def cria_usuario(body: UsuarioCreate):
    conn = get_connection()
    model = Usuarios(conn.cursor())

    if model.existe_email(body.email):
        return { 'erro': 'Este email já está cadastrado' }, 409

    usuario_id = model.create(body.nome, body.email, body.senha)
    conn.commit()
    return { 'mensagem': 'Usuário cadastrado com sucesso', 'id': usuario_id }, 201
