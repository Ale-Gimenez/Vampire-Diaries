from fastapi import FastAPI, HTTPException, status, Response, Depends, APIRouter
from typing import List

from sqlalchemy.orm import Session

from models.tipos_model import TiposModel
from models.arquivos_model import ArquivosModel
from database.database import get_db
from schemas.schemas_tipos import TiposResponse, CreateTipos, UpdateTipo
from core.deps import get_session

router = APIRouter()

@router.get("/", response_model=List[TiposResponse], status_code=status.HTTP_202_ACCEPTED, description="Retorna todos os tipos cadastrados no Banco de Dados", 
         summary="Retorna Todos os Tipos")
async def get_tipos(db: Session = Depends(get_db)):
    return db.query(TiposModel).all()

@router.post("/", status_code=status.HTTP_201_CREATED, description="Cadastrar um novo tipo no Banco de Dados", 
         summary="Cadastra um novo Tipo")
async def post_tipos(dados: CreateTipos, db: Session = Depends(get_db)):
    arquivo = db.query(ArquivosModel).filter(ArquivosModel.url_original == dados.url_arquivo).first()
    if not arquivo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Arquivo não encontrado, cadastre este arquivo primeiro"
        )
    try:
        tipo = TiposModel(nome=dados.nome, historia_origem=dados.historia_origem, arquivo_id=arquivo.id)
        db.add(tipo)
        db.commit()
        db.refresh(tipo)
        return tipo
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Erro ao cadastrar: Este tipo já possui registro no sistema."
        ) from e

@router.get("/{tipos_id}", response_model=TiposResponse, status_code=status.HTTP_202_ACCEPTED, description="Retorna um tipo cadastrado no Banco de Dados, após a busca pelo Id", 
         summary="Retorna Um Tipo")
async def get_tipo(tipos_id: int, db: Session = Depends(get_db)):
    tipo = db.query(TiposModel).filter(TiposModel.id == tipos_id).first()
    if not tipo:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail="Tipo não encontrado")
    return tipo

@router.put("/{tipos_id}", status_code=status.HTTP_202_ACCEPTED, description="Atualiza um ou vários campos de um tipo cadastrado no Banco de Dados", 
         summary="Atualiza os dados de um Tipo")
async def put_tipo(tipos_id: int, data: UpdateTipo, db: Session = Depends(get_db)):
    analise_tipo = db.query(TiposModel).filter(TiposModel.id == tipos_id).first()
    if not analise_tipo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tipo não encontrado"
        )
    if data.nome is not None:
        analise_tipo.nome = data.nome
    if data.historia_origem is not None:
        analise_tipo.historia_origem = data.historia_origem
    if data.url_arquivo is not None:
        arquivo = db.query(ArquivosModel).filter(ArquivosModel.url_original == data.url_arquivo).first()
        if not arquivo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Arquivo não encontrado"
            )
        analise_tipo.arquivo_id = arquivo.id

    db.commit()
    db.refresh(analise_tipo)

    return {
        "mensagem": "Tipo atualizado com sucesso",
        "tipo": {
            "id": analise_tipo.id,
            "nome": analise_tipo.nome,
            "historia_origem": analise_tipo.historia_origem,
            "arquivo_id": analise_tipo.arquivo_id
        }
    }

@router.delete("/{tipos_id}", status_code=status.HTTP_202_ACCEPTED, description="Deleta um tipo cadastrado no Banco de Dados pelo Id", 
         summary="Deleta um Tipo")
async def delete_tipo(tipos_id: int, db: Session = Depends(get_db)):
    tipo = db.query(TiposModel).filter(TiposModel.id == tipos_id).first()
    if not tipo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tipo não encontrado"
        )
    db.delete(tipo)
    db.commit()
    return {"detail": f"Tipo {tipos_id} deletado com sucesso!"}
