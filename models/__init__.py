# Paquete de modelos de dominio.
# Reexporta las entidades para permitir imports limpios: `from models import ...`.
from .customer import Customer
from .product import Product
from .sale import Sale

__all__ = ["Customer", "Product", "Sale"]
