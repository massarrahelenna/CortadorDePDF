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

O script é executado pelo terminal. A lógica principal é: você fornece um arquivo de **entrada** e diz quais **páginas** quer em um arquivo de **saída**.

### Sintaxe Básica

```bash
python3 cortador.py -i <arquivo_entrada.pdf> [OPÇÕES]
