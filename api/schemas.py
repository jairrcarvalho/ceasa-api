from pydantic import BaseModel


class Produto(BaseModel):
    nome: str
    unidade: str
    quantidade_embalagem: str | None
    minimo: float | None
    medio: float | None
    maximo: float | None
    procedencia: str


class Boletim(BaseModel):
    data_boletim: str
    produtos: list[Produto]