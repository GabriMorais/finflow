"""
Tipografia do ExcelOS.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Typography:

    FONT = "Calibri"

    TITLE_SIZE = 20

    SUBTITLE_SIZE = 14

    TEXT_SIZE = 11

    SMALL_SIZE = 9

    KPI_SIZE = 24