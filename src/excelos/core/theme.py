"""
Tema padrão do ExcelOS.
"""

from dataclasses import dataclass

from .palette import Palette
from .typography import Typography


@dataclass(frozen=True)
class Theme:

    palette = Palette()

    typography = Typography()