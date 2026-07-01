from excelos.engine.workbook_builder import WorkbookBuilder

from excelos.products.pricing.sheets.precificacao_sheet import PrecificacaoSheet


class WorkbookFactory:

    @staticmethod
    def build():

        wb = WorkbookBuilder()

        PrecificacaoSheet(wb.create_sheet("Precificação")).build()

        if "Sheet" in wb.workbook.sheetnames:
            del wb.workbook["Sheet"]

        return wb