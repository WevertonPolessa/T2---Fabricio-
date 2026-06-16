from sqlalchemy.orm import Session
from .models import Produto

def criar_produto(db: Session, produto):
    novo = Produto(**produto.model_dump())
    db.add(novo)
    db.commit()
    db.refresh(novo)
    return novo

def listar_produtos(db):
    return db.query(Produto).all()

def buscar_produto(db, produto_id):
    return db.query(Produto).filter(Produto.id == produto_id).first()

def atualizar_produto(db, produto_id, dados):
    produto = buscar_produto(db, produto_id)
    if produto:
        produto.nome = dados.nome
        produto.descricao = dados.descricao
        produto.preco = dados.preco
        db.commit()
        db.refresh(produto)
    return produto

def deletar_produto(db, produto_id):
    produto = buscar_produto(db, produto_id)
    if produto:
        db.delete(produto)
        db.commit()
    return produto
