from fastapi import APIRouter
from fastapi import FastAPI, HTTPException, status, Response, Depends
from sqlalchemy.orm import Session
from typing import List
import models
import database
from models import *
from schemas import AutorResponse, CreateAutores, UpdateAutor

router = APIRouter()

@router.get("/autores", response_model=List[AutorResponse], status_code=status.HTTP_202_ACCEPTED, description="Retorna todos os autores cadastrados no Banco de Dados", 
         summary="Retorna Todos os Autores")
async def get_autores(db: Session = Depends(database.get_db)):
    return db.query(models.Autores).all()

@router.post("/autores/cadastrar", status_code=status.HTTP_201_CREATED, description="Cadastrar um novo autor no Banco de Dados", 
         summary="Cadastra um novo Autor")
async def post_autores(dados: CreateAutores, db: Session = Depends(database.get_db)):
    try:
        autores = Autores(nome=dados.nome, biografia=dados.biografia)
        db.add(autores)
        db.commit()
        db.refresh(autores)
        return autores
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Erro ao cadastrar: Este autor já possui registro no sistema."
        ) from e
    
@router.get("/autores/{autores_id}", response_model=AutorResponse, status_code=status.HTTP_202_ACCEPTED, description="Retorna um autor cadastrado no Banco de Dados, após a busca pelo Id", 
         summary="Retorna Um Autor")
async def get_autor(autores_id: int, db: Session = Depends(database.get_db)):
    try:
        autor = db.query(Autores).filter(Autores.id == autores_id).first()
        return autor
    except KeyError:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail="Autor não encontrado")
    
@router.put("/autores/up/{autores_id}", status_code=status.HTTP_202_ACCEPTED, description="Atualiza um ou vários campos de um autor cadastrado no Banco de Dados", 
         summary="Atualiza os dados de um Autor")
async def put_autor(autores_id: int, data:UpdateAutor, db: Session = Depends(database.get_db)):
    analise_aut = db.query(Autores).filter(Autores.id == autores_id).first()
    if not analise_aut:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Autor não encontrado"
        )
    if data.nome is not None:
        analise_aut.nome = data.nome
    if data.biografia is not None:
        analise_aut.biografia = data.biografia

    db.commit()
    db.refresh(analise_aut)

    return {
        "mensagem": "Autor atualizado com sucesso",
        "autor": {
            "id": analise_aut.id,
            "nome": analise_aut.nome,
            "biografia": analise_aut.biografia
        }
    }

@router.delete("/autores/del/{autor_id}", status_code=status.HTTP_202_ACCEPTED, description="Deleta um autor cadastrado no Banco de Dados pelo Id", 
         summary="Deleta um Autor")
async def delete_autor(autor_id: int, db: Session = Depends(database.get_db)):
    autor = db.query(Autores).filter(Autores.id == autor_id).first()
    if not autor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Autor não encontrado"
        )
    verif_livros = db.query(Livros).filter(Livros.id_autor == autor_id).all()
    if verif_livros:
        ids_livros = [livro.id for livro in verif_livros] #Ids guardados en una lista para después poder borrar
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail={
                "mensagem": "Este autor tem livros ligados a ele e não pode ser deletado, delete seus livros primeiro. A seguir os ids dos livros:",
                "ids_livros":ids_livros
            }
        )
    # Si no tiene libros, el autor es borrado
    db.delete(autor)
    db.commit()
    return {"detail": f"Autor {autor_id} deletado com sucesso!"}