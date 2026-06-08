from fastapi import APIRouter
from fastapi import FastAPI, HTTPException, status, Response, Depends
from sqlalchemy.orm import Session
from typing import List
import models
import database
from models import *
from schemas import FamiliasResponse, CreateFamilias, UpdateFamilias

router = APIRouter()

@router.get("/familias", response_model=List[FamiliasResponse], status_code=status.HTTP_202_ACCEPTED, description="Retorna todos as familias cadastradas no Banco de Dados", 
         summary="Retorna Todas Familias")
async def get_familias(db: Session = Depends(database.get_db)):
    return db.query(models.Familias).all()

@router.post("/familias/cadastrar", status_code=status.HTTP_201_CREATED, description="Cadastrar uma nova familia no Banco de Dados", 
         summary="Cadastra uma nova Familia")
async def post_familias(dados: CreateFamilias, db: Session = Depends(database.get_db)):
    try:
        familias = Familias(nome=dados.nome, biografia=dados.biografia)
        db.add(familias)
        db.commit()
        db.refresh(familias)
        return familias
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Erro ao cadastrar: Esta familia já possui registro no sistema."
        ) from e
    
@router.get("/familias/{familias_id}", response_model=FamiliasResponse, status_code=status.HTTP_202_ACCEPTED, description="Retorna uma familia cadastrada no Banco de Dados, após a busca pelo Id", 
         summary="Retorna Uma Família")
async def get_familia(familias_id: int, db: Session = Depends(database.get_db)):
    try:
        familia = db.query(Familias).filter(Familias.id == familias_id).first()
        return familia
    except KeyError:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail="Familia não encontrada")
    
@router.put("/familias/up/{familias_id}", status_code=status.HTTP_202_ACCEPTED, description="Atualiza um ou vários campos de uma familia cadastrada no Banco de Dados", 
         summary="Atualiza os dados de uma Familia")
async def put_autor(familias_id: int, data:UpdateFamilias, db: Session = Depends(database.get_db)):
    analise_fam = db.query(Familias).filter(Familias.id == familias_id).first()
    if not analise_fam:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Familia não encontrada"
        )
    if data.nome is not None:
        analise_fam.nome = data.nome
    if data.biografia is not None:
        analise_fam.biografia = data.biografia

    db.commit()
    db.refresh(analise_fam)

    return {
        "mensagem": "Familia atualizada com sucesso",
        "familia": {
            "id": analise_fam.id,
            "nome": analise_fam.nome,
            "biografia": analise_fam.biografia
        }
    }

@router.delete("/familias/del/{autor_id}", status_code=status.HTTP_202_ACCEPTED, description="Deleta uma familia cadastrada no Banco de Dados pelo Id", 
         summary="Deleta uma Familia")
async def delete_autor(familia_id: int, db: Session = Depends(database.get_db)):
    familia = db.query(Familias).filter(Familias.id == familia_id).first()
    if not familia:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Familia não encontrada"
        )
    db.delete(familia)
    db.commit()
    return {"detail": f"Familia {familia_id} deletada com sucesso!"}