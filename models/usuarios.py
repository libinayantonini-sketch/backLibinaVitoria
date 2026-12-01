import bcrypt


class Usuarios:


    def __init__(self, cursor):
        self._cursor = cursor


    # usuarios cujo nome contem o termo buscado
    def search(self, nome):
        self._cursor.execute(
            'SELECT id, nome FROM usuarios WHERE nome LIKE %s ORDER BY nome',
            ('%' + nome + '%',))
        return [ { 'id': usuario[0], 'nome': usuario[1] }
                 for usuario in self._cursor.fetchall() ]


    # retorna o usuario se o email existir e a senha conferir com o hash
    def login(self, email, senha):
        self._cursor.execute(
            'SELECT id, nome, senha FROM usuarios WHERE email = %s',
            (email,))
        usuario = self._cursor.fetchone()
        if usuario and bcrypt.checkpw(senha.encode('utf-8'), usuario[2].encode('utf-8')):
            return usuario
        return None


    # verifica se ja existe usuario com o email informado
    def existe_email(self, email):
        self._cursor.execute(
            'SELECT id FROM usuarios WHERE email = %s',
            (email,))
        return self._cursor.fetchone() is not None


    # insere o usuario com a senha em hash bcrypt e retorna o id gerado
    def create(self, nome, email, senha):
        senha_hash = bcrypt.hashpw(senha.encode('utf-8'), bcrypt.gensalt())
        self._cursor.execute(
            'INSERT INTO usuarios (nome, email, senha) VALUES (%s, %s, %s)',
            (nome, email, senha_hash.decode('utf-8')))
        return self._cursor.lastrowid
