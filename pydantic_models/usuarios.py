import bleach

from pydantic import BaseModel, field_validator


# corpo esperado no POST /login
class UsuarioLogin(BaseModel):
    email: str
    senha: str


# corpo esperado no POST /usuarios
class UsuarioCreate(BaseModel):
    nome: str
    email: str
    senha: str

    # remove tags HTML (impede XSS)
    @field_validator('nome', 'email')
    @classmethod
    def sanitiza_texto(cls, value):
        return bleach.clean(value.strip())

    @field_validator('nome')
    @classmethod
    def valida_nome(cls, value):
        if value == '' or len(value) > 100:
            raise ValueError('O nome deve ter entre 1 e 100 caracteres')
        return value

    @field_validator('email')
    @classmethod
    def valida_email(cls, value):
        if '@' not in value or len(value) > 100:
            raise ValueError('Informe um email válido com até 100 caracteres')
        return value

    @field_validator('senha')
    @classmethod
    def valida_senha(cls, value):
        if len(value) < 6:
            raise ValueError('A senha deve ter pelo menos 6 caracteres')
        return value
