from fastapi import FastAPI, HTTPException, status, Response, Depends, APIRouter
from typing import List

from sqlalchemy.orm import Session

from models.poderes_model import PoderesModel
from models.arquivos_model import ArquivosModel
from database.database import get_db
from schemas.schemas_poderes import PoderesResponse, CreatePoderes, UpdatePoder
from core.deps import get_session

router = APIRouter()

@router.get("/", response_model=List[PoderesResponse], status_code=status.HTTP_202_ACCEPTED, description="Retorna todos os poderes cadastrados no Banco de Dados", 
         summary="Retorna Todos os Poderes")
async def get_poderes(db: Session = Depends(get_db)):
    return db.query(PoderesModel).all()

@router.post("/", status_code=status.HTTP_201_CREATED, description="Cadastrar um novo poder no Banco de Dados", 
         summary="Cadastra um novo Poder")
async def post_poderes(dados: CreatePoderes, db: Session = Depends(get_db)):
    arquivo = db.query(ArquivosModel).filter(ArquivosModel.url_original == dados.url_arquivo).first()
    if not arquivo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Arquivo não encontrado, cadastre este arquivo primeiro"
        )
    try:
        poder = PoderesModel(nome=dados.nome, descricao=dados.descricao, arquivo_id=arquivo.id)
        db.add(poder)
        db.commit()
        db.refresh(poder)
        return poder
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Erro ao cadastrar: Este poder já possui registro no sistema."
        ) from e

@router.get("/{poderes_id}", response_model=PoderesResponse, status_code=status.HTTP_202_ACCEPTED, description="Retorna um poder cadastrado no Banco de Dados, após a busca pelo Id", 
         summary="Retorna Um Poder")
async def get_poder(poderes_id: int, db: Session = Depends(get_db)):
    poder = db.query(PoderesModel).filter(PoderesModel.id == poderes_id).first()
    if not poder:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail="Poder não encontrado")
    return poder

@router.put("/{poderes_id}", status_code=status.HTTP_202_ACCEPTED, description="Atualiza um ou vários campos de um poder cadastrado no Banco de Dados", 
         summary="Atualiza os dados de um Poder")
async def put_poder(poderes_id: int, data: UpdatePoder, db: Session = Depends(get_db)):
    analise_pod = db.query(PoderesModel).filter(PoderesModel.id == poderes_id).first()
    if not analise_pod:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Poder não encontrado"
        )
    if data.nome is not None:
        analise_pod.nome = data.nome
    if data.descricao is not None:
        analise_pod.descricao = data.descricao
    if data.url_arquivo is not None:
        arquivo = db.query(ArquivosModel).filter(ArquivosModel.url_original == data.url_arquivo).first()
        if not arquivo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Arquivo não encontrado"
            )
        analise_pod.arquivo_id = arquivo.id

    db.commit()
    db.refresh(analise_pod)

    return {
        "mensagem": "Poder atualizado com sucesso",
        "poder": {
            "id": analise_pod.id,
            "nome": analise_pod.nome,
            "descricao": analise_pod.descricao,
            "arquivo_id": analise_pod.arquivo_id
        }
    }

@router.delete("/{poderes_id}", status_code=status.HTTP_202_ACCEPTED, description="Deleta um poder cadastrado no Banco de Dados pelo Id", 
         summary="Deleta um Poder")
async def delete_poder(poderes_id: int, db: Session = Depends(get_db)):
    poder = db.query(PoderesModel).filter(PoderesModel.id == poderes_id).first()
    if not poder:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Poder não encontrado"
        )
    db.delete(poder)
    db.commit()
    return {"detail": f"Poder {poderes_id} deletado com sucesso!"}
