from PyPDF2 import PdfReader, PdfWriter

def separar_pdf_paginas(arquivo_origem, paginas):
    """
    Extrai páginas específicas de um PDF e salva em arquivos separados.

    Parâmetros:
    - arquivo_origem: caminho do PDF original
    - paginas: lista com os números das páginas desejadas (1-indexadas)
    """
    leitor = PdfReader(arquivo_origem)
    total_paginas = len(leitor.pages)
    print(f"O PDF tem {total_paginas} páginas.")

    for i in paginas:
        if 1 <= i <= total_paginas:
            escritor = PdfWriter()
            escritor.add_page(leitor.pages[i - 1])
            nome_arquivo = f"pagina_{i}.pdf"
            with open(nome_arquivo, "wb") as f:
                escritor.write(f)
            print(f"Página {i} salva como '{nome_arquivo}'.")
        else:
            print(f"⚠️ Página {i} não existe (PDF tem {total_paginas} páginas).")

# Exemplo de uso
if __name__ == "__main__":
    origem = input("Caminho do PDF original: ")
    paginas_input = input("Digite as páginas que deseja extrair (ex: 1,3,5): ")
    paginas = [int(p.strip()) for p in paginas_input.split(",") if p.strip().isdigit()]
    separar_pdf_paginas(origem, paginas)
