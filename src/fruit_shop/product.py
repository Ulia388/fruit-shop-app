from dataclasses import dataclass
from typing import Optional

@dataclass
class Product:
    name: str
    description: str
    price: float
    id: Optional[int] = None