from fastapi import FastAPI, HTTPException, status, Response, Depends, APIRouter
from typing import List

from sqlalchemy.orm import Session

from models.relacionamentos_model import RelacionamentosModel
from models.personagens_model import PersonagensModel
from models.arquivos_model import ArquivosModel
from database.database import get_db
from schemas.schemas_relacionamentos import RelacionamentosResponse, CreateRelacionamentos, UpdateRelacionamento
from core.deps import get_session

router = APIRouter()

@router.get("/", response_model=List[RelacionamentosResponse], status_code=status.HTTP_202_ACCEPTED, description="Retorna todos os relacionamentos cadastrados no Banco de Dados", 
         summary="Retorna Todos os Relacionamentos")
async def get_relacionamentos(db: Session = Depends(get_db)):
    return db.query(RelacionamentosModel).all()

@router.post("/", status_code=status.HTTP_201_CREATED, description="Cadastrar um novo relacionamento no Banco de Dados", 
         summary="Cadastra um novo Relacionamento")
async def post_relacionamentos(dados: CreateRelacionamentos, db: Session = Depends(get_db)):
    personagem1 = db.query(PersonagensModel).filter(PersonagensModel.nome == dados.personagem1).first()
    if not personagem1:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="O personagem1 não existe, cadastre este personagem primeiro"
        )

    personagem2 = db.query(PersonagensModel).filter(PersonagensModel.nome == dados.personagem2).first()
    if not personagem2:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="O personagem2 não existe, cadastre este personagem primeiro"
        )

    arquivo = db.query(ArquivosModel).filter(ArquivosModel.url_original == dados.url_arquivo).first()
    if not arquivo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Arquivo não encontrado, cadastre este arquivo primeiro"
        )

    try:
        relacionamento = RelacionamentosModel(personagem1_id=personagem1.id, personagem2_id=personagem2.id,
                    tipo_relacao=dados.tipo_relacao, arquivo_id=arquivo.id)
        db.add(relacionamento)
        db.commit()
        db.refresh(relacionamento)
        return relacionamento
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Erro ao cadastrar: Este relacionamento já possui registro no sistema."
        ) from e

@router.get("/{relacionamentos_id}", response_model=RelacionamentosResponse, status_code=status.HTTP_202_ACCEPTED, description="Retorna um relacionamento cadastrado no Banco de Dados, após a busca pelo Id", 
         summary="Retorna Um Relacionamento")
async def get_relacionamento(relacionamentos_id: int, db: Session = Depends(get_db)):
    relacionamento = db.query(RelacionamentosModel).filter(RelacionamentosModel.id == relacionamentos_id).first()
    if not relacionamento:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail="Relacionamento não encontrado")
    return relacionamento

@router.put("/{relacionamentos_id}", status_code=status.HTTP_202_ACCEPTED, description="Atualiza um ou vários campos de um relacionamento cadastrado no Banco de Dados", 
         summary="Atualiza os dados de um Relacionamento")
async def put_relacionamento(relacionamentos_id: int, data: UpdateRelacionamento, db: Session = Depends(get_db)):
    analise_rel = db.query(RelacionamentosModel).filter(RelacionamentosModel.id == relacionamentos_id).first()
    if not analise_rel:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Relacionamento não encontrado"
        )
    if data.personagem1 is not None:
        personagem1 = db.query(PersonagensModel).filter(PersonagensModel.nome == data.personagem1).first()
        if not personagem1:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Personagem1 não encontrado"
            )
        analise_rel.personagem1_id = personagem1.id
    if data.personagem2 is not None:
        personagem2 = db.query(PersonagensModel).filter(PersonagensModel.nome == data.personagem2).first()
        if not personagem2:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Personagem2 não encontrado"
            )
        analise_rel.personagem2_id = personagem2.id
    if data.tipo_relacao is not None:
        analise_rel.tipo_relacao = data.tipo_relacao
    if data.url_arquivo is not None:
        arquivo = db.query(ArquivosModel).filter(ArquivosModel.url_original == data.url_arquivo).first()
        if not arquivo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Arquivo não encontrado"
            )
        analise_rel.arquivo_id = arquivo.id

    db.commit()
    db.refresh(analise_rel)

    return {
        "mensagem": "Relacionamento atualizado com sucesso",
        "relacionamento": {
            "id": analise_rel.id,
            "personagem1_id": analise_rel.personagem1_id,
            "personagem2_id": analise_rel.personagem2_id,
            "tipo_relacao": analise_rel.tipo_relacao,
            "arquivo_id": analise_rel.arquivo_id
        }
    }

@router.delete("/{relacionamentos_id}", status_code=status.HTTP_202_ACCEPTED, description="Deleta um relacionamento cadastrado no Banco de Dados pelo Id", 
         summary="Deleta um Relacionamento")
async def delete_relacionamento(relacionamentos_id: int, db: Session = Depends(get_db)):
    relacionamento = db.query(RelacionamentosModel).filter(RelacionamentosModel.id == relacionamentos_id).first()
    if not relacionamento:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Relacionamento não encontrado"
        )
    db.delete(relacionamento)
    db.commit()
    return {"detail": f"Relacionamento {relacionamentos_id} deletado com sucesso!"}
