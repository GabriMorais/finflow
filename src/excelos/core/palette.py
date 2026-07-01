"""
ExcelOS Design System
Palette

Centraliza todas as cores utilizadas pelo Framework.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Palette:
    """Paleta oficial de cores do ExcelOS."""

    # Backgrounds
    BACKGROUND = "F5F7FA"
    SURFACE = "FFFFFF"

    # Primárias
    PRIMARY = "1E3A8A"
    PRIMARY_LIGHT = "DBEAFE"

    # Sucesso
    SUCCESS = "10B981"
    SUCCESS_LIGHT = "D1FAE5"

    # Atenção
    WARNING = "F59E0B"
    WARNING_LIGHT = "FEF3C7"

    # Erro
    DANGER = "EF4444"
    DANGER_LIGHT = "FEE2E2"

    # Neutras
    TEXT = "1F2937"
    TEXT_SECONDARY = "6B7280"

    BORDER = "E5E7EB"

    WHITE = "FFFFFF"

    BLACK = "111827"