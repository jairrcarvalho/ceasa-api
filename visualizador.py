
import json
from tabulate import tabulate


def mostrar_tabela(caminho):
    with open(caminho, "r", encoding="utf-8") as arquivo:
        produtos = json.load(arquivo)

    cabecalhos = [
        "Produto",
        "Unidade",
        "Embalagem",
        "Mínimo",
        "Médio",
        "Máximo",
        "Procedência"
    ]

    linhas = []

    for produto in produtos:
        linhas.append([
            produto["nome"],
            produto["unidade"],
            produto["quantidade_embalagem"] or "-",
            produto["minimo"] if produto["minimo"] is not None else "-",
            produto["medio"] if produto["medio"] is not None else "-",
            produto["maximo"] if produto["maximo"] is not None else "-",
            produto["procedencia"] or "-"
        ])

    print(tabulate(linhas, headers=cabecalhos, tablefmt="grid"))


mostrar_tabela("resultados/dados.json")
