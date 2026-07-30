from fastapi import FastAPI, HTTPException, status, Response, Depends, APIRouter
from typing import List

from sqlalchemy.orm import Session

from models.familias_model import FamiliasModel
from models.arquivos_model import ArquivosModel
from models.personagens_model import PersonagensModel
from database.database import get_db
from schemas.schemas_familias import FamiliasResponse, CreateFamilias, UpdateFamilia
from core.deps import get_session

router = APIRouter()

@router.get("/", response_model=List[FamiliasResponse], status_code=status.HTTP_202_ACCEPTED, description="Retorna todas as familias cadastradas no Banco de Dados", 
         summary="Retorna Todas as Familias")
async def get_familias(db: Session = Depends(get_db)):
    return db.query(FamiliasModel).all()

@router.post("/", status_code=status.HTTP_201_CREATED, description="Cadastrar uma nova familia no Banco de Dados", 
         summary="Cadastra uma nova Familia")
async def post_familias(dados: CreateFamilias, db: Session = Depends(get_db)):
    arquivo = db.query(ArquivosModel).filter(ArquivosModel.url_original == dados.url_arquivo).first()
    if not arquivo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Arquivo não encontrado, cadastre este arquivo primeiro"
        )
    try:
        familia = FamiliasModel(nome=dados.nome, arquivo_id=arquivo.id)
        db.add(familia)
        db.commit()
        db.refresh(familia)
        return familia
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Erro ao cadastrar: Esta familia já possui registro no sistema."
        ) from e

@router.get("/{familias_id}", response_model=FamiliasResponse, status_code=status.HTTP_202_ACCEPTED, description="Retorna uma familia cadastrada no Banco de Dados, após a busca pelo Id", 
         summary="Retorna Uma Familia")
async def get_familia(familias_id: int, db: Session = Depends(get_db)):
    familia = db.query(FamiliasModel).filter(FamiliasModel.id == familias_id).first()
    if not familia:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail="Familia não encontrada")
    return familia

@router.put("/{familias_id}", status_code=status.HTTP_202_ACCEPTED, description="Atualiza um ou vários campos de uma familia cadastrada no Banco de Dados", 
         summary="Atualiza os dados de uma Familia")
async def put_familia(familias_id: int, data: UpdateFamilia, db: Session = Depends(get_db)):
    analise_fam = db.query(FamiliasModel).filter(FamiliasModel.id == familias_id).first()
    if not analise_fam:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Familia não encontrada"
        )
    if data.nome is not None:
        analise_fam.nome = data.nome
    if data.url_arquivo is not None:
        arquivo = db.query(ArquivosModel).filter(ArquivosModel.url_original == data.url_arquivo).first()
        if not arquivo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Arquivo não encontrado"
            )
        analise_fam.arquivo_id = arquivo.id

    db.commit()
    db.refresh(analise_fam)

    return {
        "mensagem": "Familia atualizada com sucesso",
        "familia": {
            "id": analise_fam.id,
            "nome": analise_fam.nome,
            "arquivo_id": analise_fam.arquivo_id
        }
    }

@router.delete("/{familias_id}", status_code=status.HTTP_202_ACCEPTED, description="Deleta uma familia cadastrada no Banco de Dados pelo Id", 
         summary="Deleta uma Familia")
async def delete_familia(familias_id: int, db: Session = Depends(get_db)):
    familia = db.query(FamiliasModel).filter(FamiliasModel.id == familias_id).first()
    if not familia:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Familia não encontrada"
        )
    verif_personagens = db.query(PersonagensModel).filter(PersonagensModel.familia_id == familias_id).all()
    if verif_personagens:
        ids_personagens = [p.id for p in verif_personagens]
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail={
                "mensagem": "Esta familia tem personagens ligados a ela e não pode ser deletada, delete seus personagens primeiro. A seguir os ids dos personagens:",
                "ids_personagens": ids_personagens
            }
        )
    db.delete(familia)
    db.commit()
    return {"detail": f"Familia {familias_id} deletada com sucesso!"}
