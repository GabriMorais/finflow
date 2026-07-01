from pathlib import Path
import sys

# Adiciona a pasta src ao PATH
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from excelos.core.theme import Theme


def main():
    theme = Theme()

    print("=" * 40)
    print("ExcelOS Theme Test")
    print("=" * 40)
    print("Primary:", theme.palette.PRIMARY)
    print("Success:", theme.palette.SUCCESS)
    print("Background:", theme.palette.BACKGROUND)
    print("=" * 40)


if __name__ == "__main__":
    main()