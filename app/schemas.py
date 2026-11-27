from pydantic import BaseModel

class VeiculoBase(BaseModel):
    placa: str
    marca: str
    modelo: str
    ano_fabricacao: int

class VeiculoCreate(VeiculoBase):
    pass

class VeiculoResponse(VeiculoBase):
    id: int

    class Config:
        from_attributes = True
