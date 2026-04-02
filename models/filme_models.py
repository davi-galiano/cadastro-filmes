from db import db

class Filme(db.Model):
    __tablename__ = 'filmes'

    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(120), nullable=False)
    diretor = db.Column(db.String(80), nullable=False)
    ano = db.Column(db.Integer, nullable=False)
    genero = db.Column(db.String(80), nullable=False)
    duracao = db.Column(db.Integer, nullable=False) 

    def json(self):
        return {
            'id': self.id,
            'titulo': self.titulo,
            'diretor': self.diretor,
            'ano': self.ano,
            'genero': self.genero,
            'duracao': self.duracao
        }
