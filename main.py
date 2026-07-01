from database.database import create_tables
from ui.login import Login


def main():
    create_tables()
    Login()


if __name__ == "__main__":
    main()