from utils import read_transactions
from views import main_page


def main():
    data = read_transactions("../data/operations.xlsx")
    result = main_page(data, "2024-12-20 14:00:00")
    print(result)


if __name__ == "__main__":
    main()
