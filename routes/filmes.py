from flask import Blueprint, request
from flask_jwt_extended import jwt_required
from flask_pydantic import validate

from database import get_connection
from limiter import limiter
from models.filmes import Filmes
from pydantic_models.filmes import FilmeCreate


filmes_bp = Blueprint('filmes', __name__)


# Rota de pesquisa de filmes -- inicia uma única rota lógica para filmes fora do arquivo pincipal app.py
@filmes_bp.route('/', methods=['GET'])
def busca_filmes():
    titulo = request.args.get('titulo', '').strip()
    if titulo == '':
        return { 'erro': 'Informe o parâmetro titulo' }, 400

    model = Filmes(get_connection().cursor())
    return { 'filmes': model.search(titulo) }


# POST /filmes -- insere um filme, apenas para usuarios logados (token JWT)
@filmes_bp.route('/', methods=['POST'])
@limiter.limit('10 per minute', error_message='Muitos cadastros seguidos. Tente novamente em 1 minuto.')
@jwt_required()
@validate()
def cria_filme(body: FilmeCreate):
    conn = get_connection()
    model = Filmes(conn.cursor())
    filme_id = model.create(body.titulo, body.ano, body.duracao,
                            body.classificacao, body.sinopse, body.poster)
    conn.commit()
    return { 'mensagem': 'Filme cadastrado com sucesso', 'id': filme_id }, 201
