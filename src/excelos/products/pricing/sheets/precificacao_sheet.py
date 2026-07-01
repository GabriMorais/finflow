from excelos.engine.worksheet_builder import WorksheetBuilder


class PrecificacaoSheet:

    def __init__(self, worksheet):
        self.sheet = WorksheetBuilder(worksheet)

    def build(self):

        ws = self.sheet

        # ===== Título =====

        ws.write("A1", "KIT DE PRECIFICAÇÃO")
        ws.title("A1", "KIT DE PRECIFICAÇÃO")

        # ===== Cabeçalhos =====

        headers = [
            "Ingrediente",
            "Quantidade",
            "Unidade",
            "Valor Pago",
            "Quantidade Comprada",
            "Custo Unitário",
            "Custo Utilizado"
        ]

        coluna = "A"

        for h in headers:
            ws.write(f"{coluna}3", h)
            ws.title(f"{coluna}3", h)
            coluna = chr(ord(coluna) + 1)

        # ===== Largura =====

        widths = {
            "A":30,
            "B":12,
            "C":12,
            "D":15,
            "E":20,
            "F":15,
            "G":18
        }

        for c,w in widths.items():
            ws.width(c,w)

        # ===== Fórmulas =====

        for row in range(4,104):

            ws.write(
                f"F{row}",
                f"=IF(E{row}=0,\"\",D{row}/E{row})"
            )

            ws.write(
                f"G{row}",
                f"=IF(B{row}=\"\",\"\",B{row}*F{row})"
            )

        # ===== Resumo =====

        ws.write("J3","RESUMO")
        ws.title("J3","RESUMO")

        ws.write("J5","Custo Total")
        ws.write("K5","=SUM(G4:G103)")

        ws.write("J6","Margem (%)")
        ws.write("K6",100)

        ws.write("J7","Preço de Venda")
        ws.write("K7","=K5*(1+K6/100)")

        ws.write("J9","Lucro")
        ws.write("K9","=K7-K5")

        ws.freeze("A4")
        ws.auto_filter("A3","G103")