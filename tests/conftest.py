import pytest
import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

@pytest.fixture
def conn():
    # Создаем соединение для тестов
    connection = psycopg2.connect(os.getenv("DATABASE_URL"))
    yield connection
    # После завершения всех тестов закрываем его
    connection.close()