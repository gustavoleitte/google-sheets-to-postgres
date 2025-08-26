from scripts.extract import get_planilhas
from scripts.load import add_data_to_db

if __name__ == "__main__":
    sheet = get_planilhas()
    add_data_to_db(sheet)
