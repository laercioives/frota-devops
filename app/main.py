from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from typing import List

from . import models, schemas
from .database import engine, get_db

# Cria as tabelas no banco automaticamente ao iniciar
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="API de Controle de Veículos")

# Rota para servir o Frontend
@app.get("/")
def read_index():
    return FileResponse("static/index.html")

# CREATE - Cadastrar veículo
@app.post("/api/veiculos", response_model=schemas.VeiculoResponse)
def criar_veiculo(veiculo: schemas.VeiculoCreate, db: Session = Depends(get_db)):
    db_veiculo = db.query(models.Veiculo).filter(models.Veiculo.placa == veiculo.placa.upper()).first()
    if db_veiculo:
        raise HTTPException(status_code=400, detail="Placa já cadastrada.")
    
    novo_veiculo = models.Veiculo(
        placa=veiculo.placa.upper(),
        marca=veiculo.marca,
        modelo=veiculo.modelo,
        ano_fabricacao=veiculo.ano_fabricacao
    )
    db.add(novo_veiculo)
    db.commit()
    db.refresh(novo_veiculo)
    return novo_veiculo

# READ - Listar todos os veículos
@app.get("/api/veiculos", response_model=List[schemas.VeiculoResponse])
def listar_veiculos(db: Session = Depends(get_db)):
    return db.query(models.Veiculo).all()

# UPDATE - Atualizar veículo
@app.put("/api/veiculos/{veiculo_id}", response_model=schemas.VeiculoResponse)
def atualizar_veiculo(veiculo_id: int, veiculo: schemas.VeiculoCreate, db: Session = Depends(get_db)):
    db_veiculo = db.query(models.Veiculo).filter(models.Veiculo.id == veiculo_id).first()
    if not db_veiculo:
        raise HTTPException(status_code=404, detail="Veículo não encontrado.")
    
    db_veiculo.placa = veiculo.placa.upper()
    db_veiculo.marca = veiculo.marca
    db_veiculo.modelo = veiculo.modelo
    db_veiculo.ano_fabricacao = veiculo.ano_fabricacao
    
    db.commit()
    db.refresh(db_veiculo)
    return db_veiculo

# DELETE - Remover veículo
@app.delete("/api/veiculos/{veiculo_id}")
def deletar_veiculo(veiculo_id: int, db: Session = Depends(get_db)):
    db_veiculo = db.query(models.Veiculo).filter(models.Veiculo.id == veiculo_id).first()
    if not db_veiculo:
        raise HTTPException(status_code=404, detail="Veículo não encontrado.")
    
    db.delete(db_veiculo)
    db.commit()
    return {"mensagem": "Veículo removido com sucesso"}
