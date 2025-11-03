from PyPDF2 import PdfReader, PdfWriter

def separar_pdf_paginas(arquivo_origem):
    """
    Separa cada página de um PDF em arquivos individuais.
    
    Parâmetros:
    - arquivo_origem: caminho do PDF original
    """
    leitor = PdfReader(arquivo_origem)
    total_paginas = len(leitor.pages)
    print(f"O PDF tem {total_paginas} páginas.")

    for i in range(total_paginas):
        escritor = PdfWriter()
        escritor.add_page(leitor.pages[i])
        nome_arquivo = f"pagina_{i+1}.pdf"
        with open(nome_arquivo, "wb") as f:
            escritor.write(f)
        print(f"Página {i+1} salva como '{nome_arquivo}'.")

# Exemplo de uso
if __name__ == "__main__":
    origem = input("Caminho do PDF original: ")
    separar_pdf_paginas(origem)
