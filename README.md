# PDF Splitter

A simple command-line tool built in Python to **split PDF pages** or extract specific page ranges quickly and automatically.

---

## Features

- Split a PDF into multiple parts by page range (e.g. `1-10`).
- Extract specific, non-sequential pages (e.g. `1,5,9`).
- Generate individual PDFs for *each* page of a document (split mode).
- Easy to use directly from the terminal.

---

## Requirements

- Python 3.6 or higher
- [PyPDF2](https://pypi.org/project/PyPDF2/) library

---

## Installation

1. Clone this repository or download the `cortador.py` script.
2. Install the required dependency:
    ```bash
    pip install PyPDF2
    ```

---

## Usage

This tool runs interactively — no command-line arguments needed.

1. Run the script in your terminal:
    ```bash
    python3 cortador.py
    ```

2. The script will prompt you for the path to the PDF file you want to split:
    ```
    Original PDF path:
    ```

3. Type or paste the full path to your PDF file (e.g. `documents/my_file.pdf`) and press Enter.

4. Done! The tool will display the total page count and save each page as a new PDF file in the same directory.
