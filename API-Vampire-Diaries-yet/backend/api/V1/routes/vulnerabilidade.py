from fastapi import FastAPI, HTTPException, status, Response, Depends, APIRouter
from typing import List

from sqlalchemy.orm import Session

from models.vulnerabilidades_model import VulnerabilidadesModel
from models.arquivos_model import ArquivosModel
from database.database import get_db
from schemas.schemas_vulnerabilidades import VulnerabilidadesResponse, CreateVulnerabilidades, UpdateVulnerabilidade
from core.deps import get_session

router = APIRouter()

@router.get("/", response_model=List[VulnerabilidadesResponse], status_code=status.HTTP_202_ACCEPTED, description="Retorna todas as vulnerabilidades cadastradas no Banco de Dados", 
         summary="Retorna Todas as Vulnerabilidades")
async def get_vulnerabilidades(db: Session = Depends(get_db)):
    return db.query(VulnerabilidadesModel).all()

@router.post("/", status_code=status.HTTP_201_CREATED, description="Cadastrar uma nova vulnerabilidade no Banco de Dados", 
         summary="Cadastra uma nova Vulnerabilidade")
async def post_vulnerabilidades(dados: CreateVulnerabilidades, db: Session = Depends(get_db)):
    arquivo = db.query(ArquivosModel).filter(ArquivosModel.url_original == dados.url_arquivo).first()
    if not arquivo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Arquivo não encontrado, cadastre este arquivo primeiro"
        )
    try:
        vulnerabilidade = VulnerabilidadesModel(nome=dados.nome, descricao=dados.descricao, arquivo_id=arquivo.id)
        db.add(vulnerabilidade)
        db.commit()
        db.refresh(vulnerabilidade)
        return vulnerabilidade
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Erro ao cadastrar: Esta vulnerabilidade já possui registro no sistema."
        ) from e

@router.get("/{vulnerabilidades_id}", response_model=VulnerabilidadesResponse, status_code=status.HTTP_202_ACCEPTED, description="Retorna uma vulnerabilidade cadastrada no Banco de Dados, após a busca pelo Id", 
         summary="Retorna Uma Vulnerabilidade")
async def get_vulnerabilidade(vulnerabilidades_id: int, db: Session = Depends(get_db)):
    vulnerabilidade = db.query(VulnerabilidadesModel).filter(VulnerabilidadesModel.id == vulnerabilidades_id).first()
    if not vulnerabilidade:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail="Vulnerabilidade não encontrada")
    return vulnerabilidade

@router.put("/{vulnerabilidades_id}", status_code=status.HTTP_202_ACCEPTED, description="Atualiza um ou vários campos de uma vulnerabilidade cadastrada no Banco de Dados", 
         summary="Atualiza os dados de uma Vulnerabilidade")
async def put_vulnerabilidade(vulnerabilidades_id: int, data: UpdateVulnerabilidade, db: Session = Depends(get_db)):
    analise_vul = db.query(VulnerabilidadesModel).filter(VulnerabilidadesModel.id == vulnerabilidades_id).first()
    if not analise_vul:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vulnerabilidade não encontrada"
        )
    if data.nome is not None:
        analise_vul.nome = data.nome
    if data.descricao is not None:
        analise_vul.descricao = data.descricao
    if data.url_arquivo is not None:
        arquivo = db.query(ArquivosModel).filter(ArquivosModel.url_original == data.url_arquivo).first()
        if not arquivo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Arquivo não encontrado"
            )
        analise_vul.arquivo_id = arquivo.id

    db.commit()
    db.refresh(analise_vul)

    return {
        "mensagem": "Vulnerabilidade atualizada com sucesso",
        "vulnerabilidade": {
            "id": analise_vul.id,
            "nome": analise_vul.nome,
            "descricao": analise_vul.descricao,
            "arquivo_id": analise_vul.arquivo_id
        }
    }

@router.delete("/{vulnerabilidades_id}", status_code=status.HTTP_202_ACCEPTED, description="Deleta uma vulnerabilidade cadastrada no Banco de Dados pelo Id", 
         summary="Deleta uma Vulnerabilidade")
async def delete_vulnerabilidade(vulnerabilidades_id: int, db: Session = Depends(get_db)):
    vulnerabilidade = db.query(VulnerabilidadesModel).filter(VulnerabilidadesModel.id == vulnerabilidades_id).first()
    if not vulnerabilidade:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vulnerabilidade não encontrada"
        )
    db.delete(vulnerabilidade)
    db.commit()
    return {"detail": f"Vulnerabilidade {vulnerabilidades_id} deletada com sucesso!"}
