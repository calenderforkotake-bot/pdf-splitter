# PDF Splitter

A simple and efficient command-line tool to split PDF files into individual pages or custom page ranges.

## Features

- **Split into individual pages**: Automatically split a PDF into separate files for each page
- **Custom page ranges**: Specify exactly which pages or ranges you want to extract
- **Easy to use**: Simple command-line interface with clear options
- **Lightweight**: Minimal dependencies, fast processing
- **Cross-platform**: Works on Windows, macOS, and Linux

## Installation

### Prerequisites

- Python 3.6 or higher
- pip (Python package installer)

### Setup

1. Clone this repository:
```bash
git clone https://github.com/calenderforkotake-bot/pdf-splitter.git
cd pdf-splitter
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

Split a PDF into individual pages:
```bash
python pdf_splitter.py input.pdf -o output_folder
```

### Split by Custom Ranges

Extract specific pages or ranges:
```bash
python pdf_splitter.py document.pdf -o output_folder -r 1-5 10 15-20
```

This will create three PDF files:
- `document_pages_1-5.pdf` (pages 1 through 5)
- `document_pages_10.pdf` (page 10 only)
- `document_pages_15-20.pdf` (pages 15 through 20)

### Command-Line Options

```
usage: pdf_splitter.py [-h] [-o OUTPUT] [-r RANGE [RANGE ...]] input

positional arguments:
  input                 Input PDF file path

optional arguments:
  -h, --help            Show this help message and exit
  -o OUTPUT, --output OUTPUT
                        Output directory (default: output)
  -r RANGE [RANGE ...], --ranges RANGE [RANGE ...]
                        Page ranges to split (e.g., 1-5 10 15-20).
                        If not specified, splits into individual pages.
```

## Examples

### Example 1: Split all pages individually
```bash
python pdf_splitter.py report.pdf
```
Output:
- `output/report_page_1.pdf`
- `output/report_page_2.pdf`
- `output/report_page_3.pdf`
- ...

### Example 2: Extract first 10 pages
```bash
python pdf_splitter.py document.pdf -o extracted -r 1-10
```
Output:
- `extracted/document_pages_1-10.pdf`

### Example 3: Extract multiple ranges
```bash
python pdf_splitter.py book.pdf -o chapters -r 1-25 26-50 51-75
```
Output:
- `chapters/book_pages_1-25.pdf`
- `chapters/book_pages_26-50.pdf`
- `chapters/book_pages_51-75.pdf`

### Example 4: Extract specific pages
```bash
python pdf_splitter.py slides.pdf -o selected -r 1 5 10 15 20
```
Output:
- `selected/slides_pages_1.pdf`
- `selected/slides_pages_5.pdf`
- `selected/slides_pages_10.pdf`
- `selected/slides_pages_15.pdf`
- `selected/slides_pages_20.pdf`

## Requirements

- Python 3.6+
- PyPDF2 >= 3.0.0

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Issues

If you encounter any problems or have suggestions, please open an issue on GitHub.

## Author

Created by calenderforkotake-bot

## Acknowledgments

- Built with [PyPDF2](https://pypdf2.readthedocs.io/) library
