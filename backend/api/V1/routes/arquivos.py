from fastapi import FastAPI, HTTPException, status, Response, Depends, APIRouter
from typing import List
from urllib.parse import urlparse
from pathlib import PurePosixPath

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
    # nome_original é obrigatório no Banco de Dados; como o schema só recebe a URL,
    # extraímos o nome do arquivo a partir do próprio caminho da URL.
    nome_original = PurePosixPath(urlparse(dados.url_orginal).path).name or dados.url_orginal
    try:
        arquivos = ArquivosModel(url_original=dados.url_orginal, nome_original=nome_original)
        db.add(arquivos)
        db.commit()
        db.refresh(arquivos)
        return arquivos
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Erro ao cadastrar: Este arquivo já possui registro no sistema."
        ) from e
    
@router.get("/{arquivos_id}", response_model=ArquivosResponse, status_code=status.HTTP_202_ACCEPTED, description="Retorna um arquivo cadastrado no Banco de Dados, após a busca pelo Id", 
         summary="Retorna Um Arquivo")
async def get_arquivo(arquivos_id: int, db: Session = Depends(get_db)):
    arquivo = db.query(ArquivosModel).filter(ArquivosModel.id == arquivos_id).first()
    if not arquivo:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail="Arquivo não encontrado")
    return arquivo
    
@router.put("/{arquivos_id}", status_code=status.HTTP_202_ACCEPTED, description="Atualiza um ou vários campos de um arquivos cadastrados no Banco de Dados", 
         summary="Atualiza os dados de um arquivo")
async def put_arquivos(arquivos_id: int, data:UpdateArquivo, db: Session = Depends(get_db)):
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
async def delete_arquivos(arquivos_id: int, db: Session = Depends(get_db)):
    arquivo = db.query(ArquivosModel).filter(ArquivosModel.id == arquivos_id).first()
    if not arquivo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Arquivo não encontrado"
        )
    db.delete(arquivo)
    db.commit()
    return {"detail": f"Arquivo {arquivos_id} deletado com sucesso!"}