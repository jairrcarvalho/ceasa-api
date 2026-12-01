
from pathlib import Path
from urllib.request import Request, urlopen


URL = "https://files.ceasa-ce.com.br/unsima/boletim_diario/tiangua/hortalicas_tia.pdf"

def baixar_pdf():
    pasta = Path("boletim")
    pasta.mkdir(exist_ok=True)

    destino = pasta / "boletim.pdf"
    temporario = pasta / "boletim_temp.pdf"

    requisicao = Request(
        URL,
        headers={"User-Agent": "Mozilla/5.0"}
    )

    try:
        with urlopen(requisicao, timeout=30) as resposta:
            conteudo = resposta.read()

        if not conteudo.startswith(b"%PDF"):
            raise ValueError("O endereço não retornou um PDF válido.")

        temporario.write_bytes(conteudo)
        temporario.replace(destino)

        print(f"PDF baixado com sucesso: {destino}")
        return True

    except Exception as erro:
        if temporario.exists():
            temporario.unlink()

        print(f"Erro ao baixar PDF: {erro}")
        return False

