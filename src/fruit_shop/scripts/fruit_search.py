import os
import sys
import psycopg2
from dotenv import load_dotenv
from fruit_shop.catalog import Catalog


load_dotenv()


def main():
    
    dsn = os.getenv("DATABASE_URL")
    
    try:
        with psycopg2.connect(dsn) as conn:
            catalog = Catalog(conn)
            
            # Определяем, что искать
            name = sys.argv[1] if len(sys.argv) > 1 else input("Введите фрукт: ")
            
            # Просто вызываем метод. Вся "магия" внутри catalog.py
            product = catalog.get_product(name)
            
            print(f"Результат: {product}")
            
    except KeyError as e:
        print(f"Внимание: {e}")
    except Exception as e:
        print(f"Ошибка системы: {e}")

if __name__ == "__main__":
    main()