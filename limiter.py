from flask_limiter import Limiter
from flask_limiter.util import get_remote_address


# limita a quantidade de requisicoes por IP
# fica em um arquivo separado para poder ser usado nas rotas (blueprints)
limiter = Limiter(
    get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)
