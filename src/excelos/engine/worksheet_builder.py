"""
ExcelOS Framework
Worksheet Builder
"""

from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation


class WorksheetBuilder:

    def __init__(self, worksheet):
        self.ws = worksheet

    def write(self, cell: str, value):
        self.ws[cell] = value

    def title(self, cell: str, text: str):

        c = self.ws[cell]

        c.value = text

        c.font = Font(
            bold=True,
            size=11,
            color="FFFFFF"
        )

    def fill(self, cell: str, color: str):

        self.ws[cell].fill = PatternFill(
            fill_type="solid",
            start_color=color,
            end_color=color
        )

    def center(self, cell: str):

        self.ws[cell].alignment = Alignment(
            horizontal="center",
            vertical="center"
        )

    def width(self, column: str, size: float):

        self.ws.column_dimensions[column].width = size

    def freeze(self, cell: str):

        self.ws.freeze_panes = cell

    def auto_filter(self, start: str, end: str):

        self.ws.auto_filter.ref = f"{start}:{end}"

    def number_format(self, cell_range: str, fmt: str):

        for row in self.ws[cell_range]:
            for cell in row:
                cell.number_format = fmt

    def add_dropdown(self, cell_range: str, values: list[str]):

        formula = '"' + ",".join(values) + '"'

        dv = DataValidation(
            type="list",
            formula1=formula
        )

        self.ws.add_data_validation(dv)

        dv.add(cell_range)