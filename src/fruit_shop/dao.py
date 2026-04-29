import os
import psycopg2
from psycopg2.extras import DictCursor
from dotenv import load_dotenv
from fruit_shop.product import Product


load_dotenv()


class ProductDAO:
    def __init__(self, conn):
        self.conn = conn or psycopg2.connect(os.getenv("DATABASE_URL"))

    def find_by_name(self, name):
        with self.conn.cursor(cursor_factory=DictCursor) as cur:
            cur.execute("SELECT * FROM products WHERE name ILIKE %s", (name,))
            row = cur.fetchone()
            if row:
                
                return Product(**row)
        return None