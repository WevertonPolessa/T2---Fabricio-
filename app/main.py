from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from .database import SessionLocal, engine, Base
from .schemas import ProdutoCreate, ProdutoResponse
from .crud import *

app = FastAPI(title="API CRUD Produtos")


@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/produtos", response_model=ProdutoResponse)
def criar(produto: ProdutoCreate, db: Session = Depends(get_db)):
    return criar_produto(db, produto)


@app.get("/produtos")
def listar(db: Session = Depends(get_db)):
    return listar_produtos(db)


@app.get("/produtos/{produto_id}")
def buscar(produto_id: int, db: Session = Depends(get_db)):
    produto = buscar_produto(db, produto_id)

    if not produto:
        raise HTTPException(
            status_code=404,
            detail="Produto não encontrado"
        )

    return produto


@app.put("/produtos/{produto_id}")
def atualizar(
    produto_id: int,
    dados: ProdutoCreate,
    db: Session = Depends(get_db)
):
    produto = atualizar_produto(
        db,
        produto_id,
        dados
    )

    if not produto:
        raise HTTPException(
            status_code=404,
            detail="Produto não encontrado"
        )

    return produto


@app.delete("/produtos/{produto_id}")
def deletar(produto_id: int, db: Session = Depends(get_db)):
    produto = deletar_produto(db, produto_id)

    if not produto:
        raise HTTPException(
            status_code=404,
            detail="Produto não encontrado"
        )

    return {"message": "Produto removido"}