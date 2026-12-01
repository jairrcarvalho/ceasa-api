
import json
from pathlib import Path
from .schemas import Boletim
from fastapi import APIRouter, HTTPException


router = APIRouter()

CAMINHO_JSON = (
    Path(__file__).resolve().parent.parent
    / "resultados"
    / "dados.json"
)


@router.get("/boletim", response_model= Boletim)
def obter_boletim():
    try:
        with open(CAMINHO_JSON, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)

        return dados

    except FileNotFoundError:
        raise HTTPException(
            status_code=404,
            detail="Boletim não encontrado."
        )

    except json.JSONDecodeError:
        raise HTTPException(
            status_code=500,
            detail="O arquivo do boletim contém JSON inválido."
        )
