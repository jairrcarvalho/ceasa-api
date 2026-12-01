from decimal import Decimal, InvalidOperation
import re


def tratar_unidade(unidade_original):
    unidade = unidade_original.upper().strip()

    # Identifica o tipo da unidade
    tipos = ["MOLHO", "PÉ", "KG", "CX", "SC"]

    tipo_encontrado = None

    for tipo in tipos:
        if unidade.startswith(tipo):
            tipo_encontrado = tipo
            break

    # Extrai a quantidade da embalagem
    quantidade = re.search(r"\d+\s*KG", unidade)

    quantidade_embalagem = quantidade.group().replace(" ", "") if quantidade else None

    return {
        "unidade": tipo_encontrado or unidade,
        "quantidade_embalagem": quantidade_embalagem
    }


def tratar_preco(valor):
    valor = valor.strip()

    # Valores ausentes ou indisponíveis
    if not valor:
        return None

    try:
        valor = valor.replace(".", "").replace(",", ".")
        return Decimal(valor)
    except InvalidOperation:
        return None
