import json
from flask import make_response
from db import db
from models.filme_models import Filme

def get_filmes():
    filmes = Filme.query.all()
    filmes_json = [filme.json() for filme in filmes]
    response = make_response(json.dumps(filmes_json, ensure_ascii=False, sort_keys=False))
    response.headers['Content-Type'] = 'application/json'
    return response

def get_filme_by_id(filme_id):
    filme = Filme.query.get(filme_id)
    if filme:
        response = make_response(json.dumps(filme.json(), ensure_ascii=False, sort_keys=False))
    else:
        response = make_response(json.dumps({'mensagem': 'Filme não encontrado.'}, ensure_ascii=False))
    response.headers['Content-Type'] = 'application/json'
    return response

def create_filme(filme_data):
    novo_filme = Filme(
        titulo=filme_data['titulo'],
        diretor=filme_data['diretor'],
        ano=filme_data['ano'],
        genero=filme_data['genero'],
        duracao=filme_data['duracao']   # novo campo
    )
    db.session.add(novo_filme)
    db.session.commit()
    response = make_response(
        json.dumps({
            'mensagem': 'Filme cadastrado com sucesso.',
            'filme': novo_filme.json()
        }, ensure_ascii=False, sort_keys=False)
    )
    response.headers['Content-Type'] = 'application/json'
    return response
