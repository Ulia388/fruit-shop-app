from fruit_shop.dao import ProductDAO



class Catalog:
    def __init__(self, conn):
        self.dao = ProductDAO(conn)

    def get_product(self, name):
        product = self.dao.find_by_name(name)
        
        if product is None:
            
            raise KeyError(f"Product {name} not found")
        
        
        return {
            'id': product.id,
            'name': product.name,
            'description': product.description,
            'price': product.price
        }