import bleach

from pydantic import BaseModel, field_validator


# corpo esperado no POST /filmes
class FilmeCreate(BaseModel):
    titulo: str
    ano: int
    duracao: int
    classificacao: str
    sinopse: str
    poster: str

    # remove tags HTML dos textos (impede XSS)
    @field_validator('titulo', 'classificacao', 'sinopse', 'poster')
    @classmethod
    def sanitiza_texto(cls, value):
        return bleach.clean(value.strip())

    @field_validator('titulo')
    @classmethod
    def valida_titulo(cls, value):
        if value == '' or len(value) > 100:
            raise ValueError('O título deve ter entre 1 e 100 caracteres')
        return value

    @field_validator('ano', 'duracao')
    @classmethod
    def valida_positivo(cls, value):
        if value <= 0:
            raise ValueError('O valor deve ser maior que zero')
        return value

    @field_validator('classificacao')
    @classmethod
    def valida_classificacao(cls, value):
        if value not in ['Livre', '10', '12', '14', '16', '18']:
            raise ValueError('Classificação deve ser Livre, 10, 12, 14, 16 ou 18')
        return value
