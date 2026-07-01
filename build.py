"""
ExcelOS
Build principal.
"""

from pathlib import Path
import sys

ROOT = Path(__file__).parent
SRC = ROOT / "src"

sys.path.insert(0, str(SRC))

from excelos.products.pricing.workbook_factory import WorkbookFactory


OUTPUT_DIR = ROOT / "dist"
OUTPUT_DIR.mkdir(exist_ok=True)


def main():

    workbook = WorkbookFactory.build()

    output_file = OUTPUT_DIR / "Kit_Precificacao.xlsx"

    workbook.save(output_file)

    print("=" * 50)
    print("Produto gerado com sucesso!")
    print(output_file)
    print("=" * 50)


if __name__ == "__main__":
    main()