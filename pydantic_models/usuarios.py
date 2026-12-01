from pydantic import BaseModel


# corpo esperado no POST /login
class UsuarioLogin(BaseModel):
    email: str
    senha: str
