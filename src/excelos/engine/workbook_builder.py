"""
ExcelOS Framework
Workbook Builder

Responsável por criar e gerenciar a pasta de trabalho (Workbook).
Nenhum outro módulo deve acessar o OpenPyXL diretamente.
"""

from pathlib import Path

from openpyxl import Workbook


class WorkbookBuilder:
    """
    Classe responsável por criar e salvar arquivos Excel.
    """

    def __init__(self) -> None:
        self.workbook = Workbook()

    @property
    def active_sheet(self):
        """
        Retorna a planilha ativa.
        """
        return self.workbook.active

    def set_title(self, title: str) -> None:
        """
        Define o nome da planilha ativa.
        """
        self.active_sheet.title = title

    def create_sheet(self, title: str):
        """
        Cria uma nova planilha.
        """
        return self.workbook.create_sheet(title=title)

    def save(self, filename: str) -> Path:
        """
        Salva o arquivo na pasta dist.
        """

        dist = Path("dist")
        dist.mkdir(exist_ok=True)

        filepath = dist / filename

        self.workbook.save(filepath)

        return filepath