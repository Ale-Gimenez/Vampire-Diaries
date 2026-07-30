from fastapi import FastAPI, HTTPException, status, Response, Depends, APIRouter
from typing import List

from sqlalchemy.orm import Session

from models.lugares_model import LugaresModel
from models.arquivos_model import ArquivosModel
from database.database import get_db
from schemas.schemas_lugares import LugaresResponse, CreateLugares, UpdateLugar
from core.deps import get_session

router = APIRouter()

@router.get("/", response_model=List[LugaresResponse], status_code=status.HTTP_202_ACCEPTED, description="Retorna todos os lugares cadastrados no Banco de Dados", 
         summary="Retorna Todos os Lugares")
async def get_lugares(db: Session = Depends(get_db)):
    return db.query(LugaresModel).all()

@router.post("/", status_code=status.HTTP_201_CREATED, description="Cadastrar um novo lugar no Banco de Dados", 
         summary="Cadastra um novo Lugar")
async def post_lugares(dados: CreateLugares, db: Session = Depends(get_db)):
    arquivo = db.query(ArquivosModel).filter(ArquivosModel.url_original == dados.url_arquivo).first()
    if not arquivo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Arquivo não encontrado, cadastre este arquivo primeiro"
        )
    try:
        lugar = LugaresModel(nome=dados.nome, descricao=dados.descricao, arquivo_id=arquivo.id)
        db.add(lugar)
        db.commit()
        db.refresh(lugar)
        return lugar
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Erro ao cadastrar: Este lugar já possui registro no sistema."
        ) from e

@router.get("/{lugares_id}", response_model=LugaresResponse, status_code=status.HTTP_202_ACCEPTED, description="Retorna um lugar cadastrado no Banco de Dados, após a busca pelo Id", 
         summary="Retorna Um Lugar")
async def get_lugar(lugares_id: int, db: Session = Depends(get_db)):
    lugar = db.query(LugaresModel).filter(LugaresModel.id == lugares_id).first()
    if not lugar:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail="Lugar não encontrado")
    return lugar

@router.put("/{lugares_id}", status_code=status.HTTP_202_ACCEPTED, description="Atualiza um ou vários campos de um lugar cadastrado no Banco de Dados", 
         summary="Atualiza os dados de um Lugar")
async def put_lugar(lugares_id: int, data: UpdateLugar, db: Session = Depends(get_db)):
    analise_lug = db.query(LugaresModel).filter(LugaresModel.id == lugares_id).first()
    if not analise_lug:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Lugar não encontrado"
        )
    if data.nome is not None:
        analise_lug.nome = data.nome
    if data.descricao is not None:
        analise_lug.descricao = data.descricao
    if data.url_arquivo is not None:
        arquivo = db.query(ArquivosModel).filter(ArquivosModel.url_original == data.url_arquivo).first()
        if not arquivo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Arquivo não encontrado"
            )
        analise_lug.arquivo_id = arquivo.id

    db.commit()
    db.refresh(analise_lug)

    return {
        "mensagem": "Lugar atualizado com sucesso",
        "lugar": {
            "id": analise_lug.id,
            "nome": analise_lug.nome,
            "descricao": analise_lug.descricao,
            "arquivo_id": analise_lug.arquivo_id
        }
    }

@router.delete("/{lugares_id}", status_code=status.HTTP_202_ACCEPTED, description="Deleta um lugar cadastrado no Banco de Dados pelo Id", 
         summary="Deleta um Lugar")
async def delete_lugar(lugares_id: int, db: Session = Depends(get_db)):
    lugar = db.query(LugaresModel).filter(LugaresModel.id == lugares_id).first()
    if not lugar:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Lugar não encontrado"
        )
    db.delete(lugar)
    db.commit()
    return {"detail": f"Lugar {lugares_id} deletado com sucesso!"}
