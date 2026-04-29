import pytest
from fruit_shop.catalog import Catalog

def test_get_product_success(conn):
    catalog = Catalog(conn)
    
    # Ищем банан, который точно есть в твоем INSERT
    result = catalog.get_product('banana')
    
    assert result['name'] == 'banana'
    assert result['price'] == 50
    assert result['description'] == 'yellow fruit'

def test_get_product_case_sensitivity(conn):
    catalog = Catalog(conn)
    
    # Если в базе 'apple' (маленькими), а мы ищем 'Apple' (большой)
    # Это проверит, как твой DAO обрабатывает регистр
    try:
        result = catalog.get_product('Apple')
        assert result['name'] == 'apple'
    except KeyError:
        # Если поиск чувствителен к регистру, это тоже результат
        pytest.fail("Поиск не нашел товар из-за большой буквы!")

def test_get_product_not_found(conn):
    catalog = Catalog(conn)
    
    # Проверяем, что на несуществующий фрукт выбрасывается KeyError
    with pytest.raises(KeyError) as excinfo:
        catalog.get_product('dragonfruit')
    
    # Проверяем текст ошибки (как в задании)
    assert "Product dragonfruit not found" in str(excinfo.value)