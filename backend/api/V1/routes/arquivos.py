from fastapi import FastAPI, HTTPException, status, Response, Depends, APIRouter
from typing import List

from sqlalchemy.orm import Session

from models.arquivos_model import ArquivosModel
from database.database import get_db
from schemas.schemas_arquivos import ArquivosResponse, CreateArquivos, UpdateArquivo
from core.deps import get_session

router = APIRouter()

@router.get("/", response_model=List[ArquivosResponse], status_code=status.HTTP_202_ACCEPTED, description="Retorna todos os arquivos cadastrados no Banco de Dados", 
         summary="Retorna Todos os Arquivos")
async def get_arquivos(db: Session = Depends(get_db)):
    return db.query(ArquivosModel).all()

@router.post("/", status_code=status.HTTP_201_CREATED, description="Cadastrar um novo arquivo no Banco de Dados", 
         summary="Cadastra um novo Arquivo")
async def post_arquivos(dados: CreateArquivos, db: Session = Depends(get_db)):
    try:
        arquivos = ArquivosModel(url_original=dados.url_orginal)
        db.add(arquivos)
        db.commit()
        db.refresh(arquivos)
        return arquivos
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Erro ao cadastrar: Este arquivo já possui registro no sistema."
        ) from e
    
@router.get("/{arquivos_id}", response_model=ArquivosResponse, status_code=status.HTTP_202_ACCEPTED, description="Retorna um arquivo cadastrado no Banco de Dados, após a busca pelo Id", 
         summary="Retorna Um Arquivo")
async def get_arquivos(arquivos_id: int, db: Session = Depends(get_db)):
    try:
        arquivo = db.query(ArquivosModel).filter(ArquivosModel.id == arquivos_id).first()
        return arquivo
    except KeyError:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail="Arquivo não encontrado")
    
@router.put("/{arquivos_id}", status_code=status.HTTP_202_ACCEPTED, description="Atualiza um ou vários campos de um arquivos cadastrados no Banco de Dados", 
         summary="Atualiza os dados de um arquivo")
async def put_arquivos(arquivos_id: int, data:UpdateArquivos, db: Session = Depends(get_db)):
    analise_arqui = db.query(ArquivosModel).filter(ArquivosModel.id == arquivos_id).first()
    if not analise_arqui:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Arquivo não encontrado"
        )
    if data.url_original is not None:
        analise_arqui.url_original = data.url_original

    db.commit()
    db.refresh(analise_arqui)

    return {
        "mensagem": "Arquivo atualizado com sucesso",
        "arquivos": {
            "id": analise_arqui.id,
            "url_original": analise_arqui.url_original
        }
    }

@router.delete("/{arquivos_id}", status_code=status.HTTP_202_ACCEPTED, description="Deleta um arquivo cadastrado no Banco de Dados pelo Id", 
         summary="Deleta um Arquivo")
async def delete_arquivos(arquivo_id: int, db: Session = Depends(get_db)):
    arquivo = db.query(ArquivosModel).filter(ArquivosModel.id == arquivo_id).first()
    if not arquivo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Arquivo não encontrado"
        )
    db.delete(arquivo)
    db.commit()
    return {"detail": f"Arquivo {arquivo_id} deletado com sucesso!"}