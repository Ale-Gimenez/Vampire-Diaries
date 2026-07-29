from fastapi import FastAPI, HTTPException, status, Response, Depends, APIRouter
from typing import List

from sqlalchemy.orm import Session

from models.personagens_model import PersonagensModel
from models.familias_model import FamiliasModel
from models.arquivos_model import ArquivosModel
from database.database import get_db
from schemas.schemas_personagens import PersonagensResponse, CreatePersonagens, UpdatePersonagem
from core.deps import get_session

router = APIRouter()

@router.get("/", response_model=List[PersonagensResponse], status_code=status.HTTP_202_ACCEPTED, description="Retorna todos os personagens cadastrados no Banco de Dados", 
         summary="Retorna Todos os Personagens")
async def get_personagens(db: Session = Depends(get_db)):
    return db.query(PersonagensModel).all()

@router.post("/", status_code=status.HTTP_201_CREATED, description="Cadastrar um novo personagem no Banco de Dados", 
         summary="Cadastra um novo Personagem")
async def post_personagens(dados: CreatePersonagens, db: Session = Depends(get_db)):
    familia = db.query(FamiliasModel).filter(FamiliasModel.nome == dados.familia).first()
    if not familia:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="A familia não existe, cadastre esta familia primeiro"
        )

    arquivo = db.query(ArquivosModel).filter(ArquivosModel.url_original == dados.url_arquivo).first()
    if not arquivo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Arquivo não encontrado, cadastre este arquivo primeiro"
        )

    try:
        personagem = PersonagensModel(nome=dados.nome, descricao=dados.descricao,
                    familia_id=familia.id, arquivo_id=arquivo.id)
        db.add(personagem)
        db.commit()
        db.refresh(personagem)
        return personagem
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Erro ao cadastrar: Este personagem já possui registro no sistema."
        ) from e

@router.get("/{personagens_id}", response_model=PersonagensResponse, status_code=status.HTTP_202_ACCEPTED, description="Retorna um personagem cadastrado no Banco de Dados, após a busca pelo Id", 
         summary="Retorna Um Personagem")
async def get_personagem(personagens_id: int, db: Session = Depends(get_db)):
    personagem = db.query(PersonagensModel).filter(PersonagensModel.id == personagens_id).first()
    if not personagem:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail="Personagem não encontrado")
    return personagem

@router.put("/{personagens_id}", status_code=status.HTTP_202_ACCEPTED, description="Atualiza um ou vários campos de um personagem cadastrado no Banco de Dados", 
         summary="Atualiza os dados de um Personagem")
async def put_personagem(personagens_id: int, data: UpdatePersonagem, db: Session = Depends(get_db)):
    analise_pers = db.query(PersonagensModel).filter(PersonagensModel.id == personagens_id).first()
    if not analise_pers:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Personagem não encontrado"
        )
    if data.nome is not None:
        analise_pers.nome = data.nome
    if data.descricao is not None:
        analise_pers.descricao = data.descricao
    if data.familia is not None:
        familia = db.query(FamiliasModel).filter(FamiliasModel.nome == data.familia).first()
        if not familia:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Familia não encontrada"
            )
        analise_pers.familia_id = familia.id
    if data.url_arquivo is not None:
        arquivo = db.query(ArquivosModel).filter(ArquivosModel.url_original == data.url_arquivo).first()
        if not arquivo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Arquivo não encontrado"
            )
        analise_pers.arquivo_id = arquivo.id

    db.commit()
    db.refresh(analise_pers)

    return {
        "mensagem": "Personagem atualizado com sucesso",
        "personagem": {
            "id": analise_pers.id,
            "nome": analise_pers.nome,
            "descricao": analise_pers.descricao,
            "familia_id": analise_pers.familia_id,
            "arquivo_id": analise_pers.arquivo_id
        }
    }

@router.delete("/{personagens_id}", status_code=status.HTTP_202_ACCEPTED, description="Deleta um personagem cadastrado no Banco de Dados pelo Id", 
         summary="Deleta um Personagem")
async def delete_personagem(personagens_id: int, db: Session = Depends(get_db)):
    personagem = db.query(PersonagensModel).filter(PersonagensModel.id == personagens_id).first()
    if not personagem:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Personagem não encontrado"
        )
    db.delete(personagem)
    db.commit()
    return {"detail": f"Personagem {personagens_id} deletado com sucesso!"}
