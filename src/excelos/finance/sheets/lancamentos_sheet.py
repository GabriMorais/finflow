from excelos.engine.worksheet_builder import WorksheetBuilder
from excelos.core.theme import Theme


class LancamentosSheet:

    HEADERS = [
        "Data",
        "Descrição",
        "Tipo",
        "Categoria",
        "Valor",
        "Mês"
    ]

    WIDTHS = {
        "A": 14,
        "B": 35,
        "C": 16,
        "D": 22,
        "E": 16,
        "F": 18,
    }

    TIPOS = [
        "Receita",
        "Despesa"
    ]

    CATEGORIAS = [
        "Moradia",
        "Alimentação",
        "Transporte",
        "Saúde",
        "Educação",
        "Lazer",
        "Investimentos",
        "Salário",
        "Outros"
    ]

    def __init__(self, worksheet):

        self.sheet = WorksheetBuilder(worksheet)
        self.theme = Theme()

    def build(self):

        for coluna, largura in self.WIDTHS.items():
            self.sheet.width(coluna, largura)

        for indice, titulo in enumerate(self.HEADERS, start=1):

            celula = f"{chr(64+indice)}1"

            self.sheet.title(celula, titulo)

            self.sheet.fill(
                celula,
                self.theme.palette.PRIMARY
            )

            self.sheet.center(celula)

        self.sheet.freeze("A2")

        self.sheet.auto_filter("A1", "F1")

        # Listas suspensas

        self.sheet.add_dropdown(
            "C2:C500",
            self.TIPOS
        )

        self.sheet.add_dropdown(
            "D2:D500",
            self.CATEGORIAS
        )

        # Formato moeda

        self.sheet.number_format(
            "E2:E500",
            'R$ #,##0.00'
        )

        # Fórmula do mês

        ws = self.sheet.ws

        for linha in range(2, 501):

            ws[f"F{linha}"] = f'=TEXT(A{linha},"mmmm")'