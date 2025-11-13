class Producto:
    def __init__(self, id, nombre, descripcion, precio, cantidad):
        self.id=id
        self.nombre=nombre
        self.descripcion=descripcion
        self.precio = precio
        self.cantidad = cantidad
    
    def __repr__(self):
        return f"Producto({self.id},{self.nombre},{self.precio},{self.cantidad})"
    
class CRUDProductos:
    def __init__(self):
        self.productos=[]

    def crear_producto(self,producto):
        #Validar que el producto no exista
        if any(p.id==producto.id for p in self.productos):
            raise ValueError("El ID del producto ya existe.")
        self.productos.append(producto)

        return producto
    
    def leer_producto(self,id):
        for p in self.productos:
            if p.id == id:
                return p
            
            raise ValueError("Producto no encontrado.")
        
    def actualizar_producto(self, id, **kwargs):
        producto = self.leer_producto(id)
        for clave, valor in kwargs.items():
            if hasattr(producto,clave):
                setattr(producto.clave.valor)
        return producto
    
    def eliminar_producto(self,id):
        producto = self.leer_producto(id)
        self.productos.remove(producto)

        return True
    def listar_productos(self):
        return self.productos
    
if __name__=="__main__":
        crud = CRUDProductos()
        p1 = Producto(1,"Computador","Computador Portatil",2200000,2)
        crud.crear_productos(p1)
        print(crud.listar_productos())
