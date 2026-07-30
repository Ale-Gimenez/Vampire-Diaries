from fastapi import FastAPI, HTTPException, status, Response, Depends, APIRouter
from typing import List

from sqlalchemy.orm import Session

from models.linhagensd_model import LinhagensDoppelgangerModel
from models.arquivos_model import ArquivosModel
from database.database import get_db
from schemas.schemas_linhagem import LinhagensDopperlgangerResponse, CreateLinhagensDoppelganger, UpdateLinhagemDoppelganger
from core.deps import get_session

router = APIRouter()

@router.get("/", response_model=List[LinhagensDopperlgangerResponse], status_code=status.HTTP_202_ACCEPTED, description="Retorna todas as linhagens doppelganger cadastradas no Banco de Dados", 
         summary="Retorna Todas as Linhagens Doppelganger")
async def get_doppelgangers(db: Session = Depends(get_db)):
    return db.query(LinhagensDoppelgangerModel).all()

@router.post("/", status_code=status.HTTP_201_CREATED, description="Cadastrar uma nova linhagem doppelganger no Banco de Dados", 
         summary="Cadastra uma nova Linhagem Doppelganger")
async def post_doppelgangers(dados: CreateLinhagensDoppelganger, db: Session = Depends(get_db)):
    arquivo = db.query(ArquivosModel).filter(ArquivosModel.url_original == dados.url_arquivo).first()
    if not arquivo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Arquivo não encontrado, cadastre este arquivo primeiro"
        )
    try:
        doppelganger = LinhagensDoppelgangerModel(nome=dados.nome, arquivo_id=arquivo.id)
        db.add(doppelganger)
        db.commit()
        db.refresh(doppelganger)
        return doppelganger
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Erro ao cadastrar: Esta linhagem já possui registro no sistema."
        ) from e

@router.get("/{linhagens_id}", response_model=LinhagensDopperlgangerResponse, status_code=status.HTTP_202_ACCEPTED, description="Retorna uma linhagem doppelganger cadastrada no Banco de Dados, após a busca pelo Id", 
         summary="Retorna Uma Linhagem Doppelganger")
async def get_doppelganger(linhagens_id: int, db: Session = Depends(get_db)):
    doppelganger = db.query(LinhagensDoppelgangerModel).filter(LinhagensDoppelgangerModel.id == linhagens_id).first()
    if not doppelganger:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail="Linhagem Doppelganger não encontrada")
    return doppelganger

@router.put("/{linhagens_id}", status_code=status.HTTP_202_ACCEPTED, description="Atualiza um ou vários campos de uma linhagem doppelganger cadastrada no Banco de Dados", 
         summary="Atualiza os dados de uma Linhagem Doppelganger")
async def put_doppelganger(linhagens_id: int, data: UpdateLinhagemDoppelganger, db: Session = Depends(get_db)):
    analise_dop = db.query(LinhagensDoppelgangerModel).filter(LinhagensDoppelgangerModel.id == linhagens_id).first()
    if not analise_dop:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Linhagem Doppelganger não encontrada"
        )
    if data.nome is not None:
        analise_dop.nome = data.nome
    if data.url_arquivo is not None:
        arquivo = db.query(ArquivosModel).filter(ArquivosModel.url_original == data.url_arquivo).first()
        if not arquivo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Arquivo não encontrado"
            )
        analise_dop.arquivo_id = arquivo.id

    db.commit()
    db.refresh(analise_dop)

    return {
        "mensagem": "Linhagem Doppelganger atualizada com sucesso",
        "linhagem": {
            "id": analise_dop.id,
            "nome": analise_dop.nome,
            "arquivo_id": analise_dop.arquivo_id
        }
    }

@router.delete("/{linhagens_id}", status_code=status.HTTP_202_ACCEPTED, description="Deleta uma linhagem doppelganger cadastrada no Banco de Dados pelo Id", 
         summary="Deleta uma Linhagem Doppelganger")
async def delete_doppelganger(linhagens_id: int, db: Session = Depends(get_db)):
    doppelganger = db.query(LinhagensDoppelgangerModel).filter(LinhagensDoppelgangerModel.id == linhagens_id).first()
    if not doppelganger:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Linhagem Doppelganger não encontrada"
        )
    db.delete(doppelganger)
    db.commit()
    return {"detail": f"Linhagem Doppelganger {linhagens_id} deletada com sucesso!"}
