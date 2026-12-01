from extrator import extrair_produtos
from exportador import exportar_json
from baixar_pdf import baixar_pdf


def executar():
    print('Iniciando atualização de boletim CEASA Tianguá.')
    caminho = "boletim/boletim.pdf"
    
    try:
        if not baixar_pdf():
            print('Processo interrompido: falha no download.')


        resultado = extrair_produtos(caminho)
    

        if not resultado or not resultado.get('produtos'):
            print("processo interrompido: nenhum  produto encontrado.")
        
        
        exportar_json(resultado, "resultados/dados.json")

    
        print('Atualização concluida.')
    
    except Exception as erro:
        print(f"Erro durante a atualização: {erro}")
            
    
    
if __name__ == '__main__':
    executar()    