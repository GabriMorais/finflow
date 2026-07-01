from excelos.engine.workbook_builder import WorkbookBuilder

from excelos.finance.sheets.lancamentos_sheet import LancamentosSheet


class WorkbookFactory:

    def build(self):

        workbook = WorkbookBuilder()

        workbook.set_title("Lançamentos")

        workbook.create_sheet("Planejamento")

        workbook.create_sheet("Dashboard")

        LancamentosSheet(
            workbook.workbook["Lançamentos"]
        ).build()

        return workbook