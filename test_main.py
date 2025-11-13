import pytest
from main import Producto, CRUDProductos

@pytest.fixture
def crud():
    return CRUDProductos()

def test_crear_producto_exitoso(crud):
    p = Producto(1, "Mouse", "Mouse óptico", 50000, 20)
    crud.crear_producto(p)
    assert len(crud.listar_productos()) == 1

def test_crear_producto_id_duplicado(crud):
    p1 = Producto(1, "Mouse", "Mouse óptico", 50000, 20)
    p2 = Producto(1, "Teclado", "Teclado mecánico", 100000, 10)
    crud.crear_producto(p1)
    with pytest.raises(ValueError):
        crud.crear_producto(p2)

def test_leer_producto_exitoso(crud):
    p = Producto(1, "Monitor", "24 pulgadas", 600000, 5)
    crud.crear_producto(p)
    resultado = crud.leer_producto(1)
    assert resultado.nombre == "Monitor"

def test_leer_producto_inexistente(crud):
    with pytest.raises(ValueError):
        crud.leer_producto(999)

def test_actualizar_producto_exitoso(crud):
    p = Producto(1, "Portátil", "Core i5", 3000000, 3)
    crud.crear_producto(p)
    crud.actualizar_producto(1, precio=3500000)
    assert crud.leer_producto(1).precio == 3500000

def test_eliminar_producto_exitoso(crud):
    p = Producto(1, "UTP", "7 metros", 20000, 15)
    crud.crear_producto(p)
    resultado = crud.eliminar_producto(1)
    assert resultado is True
    assert len(crud.listar_productos()) == 0
