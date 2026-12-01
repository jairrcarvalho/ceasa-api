from tratamento import tratar_unidade, tratar_preco
import re
import pymupdf as fitz


def extrair_produtos(caminho):

    with fitz.open(caminho) as pdf:
        if pdf.page_count == 0:
            raise ValueError("O pdf não possui páginas.")
        
        pdf = fitz.open(caminho)
        pagina = pdf[0]

    
        palavras = pagina.get_text("words")
        texto = pagina.get_text("text")

    # Considerar somente a região da tabela
    resultado_data = re.search(
        r"\d{2}/\d{2}/\d{4}", 
        texto # type: ignore
    ) # type: ignore
    
    if not resultado_data:
        raise ValueError("Não foi possivel identificar a data do boletim.")
    
    
    palavras = [
        p for p in palavras
        if 88 <= p[1] <= 650 # type: ignore
    ]
    
    
    data_boletim = resultado_data.group() if resultado_data else None

    # Ordenar por posição vertical e horizontal
    palavras.sort(key=lambda p: (p[1], p[0]))

    # Agrupar palavras por linha
    linhas = []

    for palavra in palavras:

        x0, y0, x1, y1, texto = palavra[:5]

        if not linhas or abs(y0 - linhas[-1]["y"]) > 2:
            linhas.append({
                "y": y0,
                "palavras": []
            })

        linhas[-1]["palavras"].append((x0, texto))

    produtos = []
    for linha in linhas:

        colunas = {
            "nome": [],
            "unidade": [],
            "minimo": [],
            "medio": [],
            "maximo": [],
            "procedencia": []
        }

        for x, texto in sorted(linha["palavras"]):

            if x < 150:
                colunas["nome"].append(texto)
            elif x < 220:
                colunas["unidade"].append(texto)
            elif x < 280:
                pass
            elif x < 340:
                colunas["minimo"].append(texto)
            elif x < 400:
                colunas["medio"].append(texto)
            elif x < 460:
                colunas["maximo"].append(texto)
            else:
                colunas["procedencia"].append(texto)

        dados = {
            chave: " ".join(valor)
            for chave, valor in colunas.items()
        }

        # Ignorar títulos de categorias
        if not dados["unidade"]:
            continue
        
        unidade_tratada = tratar_unidade(dados["unidade"])


        produto = {
            "nome": dados["nome"],
            "unidade": unidade_tratada["unidade"],
            "quantidade_embalagem": unidade_tratada["quantidade_embalagem"],
            "minimo": tratar_preco(dados["minimo"]),
            "medio": tratar_preco(dados["medio"]),
            "maximo": tratar_preco(dados["maximo"]),
            "procedencia": dados["procedencia"]
        }

        produtos.append(produto)

    pdf.close()

    return {
        'data_boletim': data_boletim,
        'produtos':produtos
    }