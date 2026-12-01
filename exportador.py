
import json
from pathlib import Path
from decimal import Decimal


def exportar_json(resultado, caminho):
    destino = Path(caminho)
    destino.parent.mkdir(parents=True, exist_ok = True)
    
    temporario = destino.with_name(
        f"{destino.stem}_temp{destino.suffix}"
    )
    
    dados = {
        "data_boletim": resultado["data_boletim"],
        "produtos": []
            }

    for produto in resultado["produtos"]:
        registro = produto.copy()

        for campo in ["minimo", "medio", "maximo"]:
            valor = registro[campo]

            if isinstance(valor, Decimal):
                registro[campo] = float(valor)

        dados['produtos'].append(registro)


    try:
        with open(temporario, "w", encoding="utf-8") as arquivo:
            json.dump(
                dados,
                arquivo,
                ensure_ascii=False,
                indent=4
            )
            
        print("original {destino}")
        print('temporario {temporario}')
            
        temporario.replace(destino)
        print(f"JSON exportado com sucesso: {destino}")
        
        
    
    except Exception:
            if temporario.exists():
                temporario.unlink()
            
            raise    
