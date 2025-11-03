# CortadorDePDF

O **CortadorDePDF** é uma ferramenta simples de linha de comando desenvolvida em Python para **separar páginas de arquivos PDF** ou criar recortes de páginas específicas de forma rápida e automatizada.

---

## Funcionalidades

* Separar um PDF em várias partes por intervalos de páginas (ex: `1-10`).
* Extrair páginas específicas e não sequenciais (ex: `1,5,9`).
* Gerar PDFs individuais para *cada* página de um documento (modo "split").
* Fácil de usar através do terminal.

---

## Pré-requisitos

* Python 3.6 ou superior
* Biblioteca [PyPDF2](https://pypi.org/project/PyPDF2/)

---

## Instalação

1.  Clone este repositório ou baixe o script `cortador.py`.
2.  Instale a dependência necessária:
    ```bash
    pip install PyPDF2
    ```

---

## Como Usar

Esta ferramenta funciona de modo interativo. Você não precisa passar argumentos ao executá-la.

1.  Rode o script no seu terminal:
    ```bash
    python3 cortador.py
    ```

2.  O script vai solicitar o caminho para o arquivo que você deseja dividir:
    ```
    Caminho do PDF original:
    ```

3.  Digite ou cole o caminho completo do seu arquivo PDF (ex: `documentos/meu_arquivo.pdf`) e pressione Enter.

4.  Pronto! A ferramenta irá informar o total de páginas e salvará cada uma delas como um novo arquivo PDF no mesmo diretório.
