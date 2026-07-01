from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from excelos.engine.workbook_builder import WorkbookBuilder
from excelos.engine.worksheet_builder import WorksheetBuilder

from excelos.core.theme import Theme


def main():

    theme = Theme()

    workbook = WorkbookBuilder()

    workbook.set_title("Dashboard")

    sheet = WorksheetBuilder(
        workbook.active_sheet
    )

    sheet.width("A", 35)

    sheet.title(
        "A1",
        "FinFlow"
    )

    sheet.fill(
        "A1",
        theme.palette.PRIMARY
    )

    sheet.center("A1")

    workbook.save("teste.xlsx")

    print("Workbook criado com sucesso!")


if __name__ == "__main__":
    main()