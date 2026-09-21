# CRUD REGISTRO DE PRODUCTOS #

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI() #creacion de la instancia fastApi

# Entidad objetivo la cual será tomada como referencia para realizar el CRUD de la Gestion de productos
class Producto(BaseModel):
    id: int
    nombre: str
    precio: float
    stock: int

# Lista simuladora de persistencia temporal de datos en memoria
productos_db : List[Producto] = []
contador_id = 1

# Endpoint Raiz
@app.get("/")
async def inicio():
    return {"Mensaje": "API Gestión de productos escolares y tecnológicos"}

# Endpoint para la Inserción de un nuevo producto
@app.post("/productos", response_model=Producto)
async def crear_producto(producto: Producto):
    global contador_id
    producto.id = contador_id
    productos_db.append(producto)
    contador_id += 1
    return producto

# Endpoint para el listado de todos los productos
@app.get("/productos", response_model=List[Producto])
async def listar_productos():
    return productos_db

# Endpoint para la obtencion de un producto específico mediante el parametro
@app.get("/productos/{producto_id}", response_model= Producto)
async def obtener_producto(producto_id : int):
    for producto in productos_db:
        if producto.id == producto_id:
           return producto
    raise HTTPException(status_code=404, detail="Producto no encontrado") 

# Endpoint para la Modificación/Reemplazo total de un producto por ID
@app.put("/productos/{producto_id}", response_model=Producto)
async def actualizar_producto(producto_id : int, producto_actualizado : Producto):
    for producto in productos_db:
        if producto.id == producto_id:
            producto.nombre = producto_actualizado.nombre
            producto.precio = producto_actualizado.precio
            producto.stock = producto_actualizado.stock
            return producto
    raise HTTPException(status_code=404, detail="Producto no encontrado") 

# Eliminación del producto en memoria por ID
@app.delete("/productos/{producto_id}")
async def eliminar_producto(producto_id: int):
    for producto in productos_db:
        if producto.id == producto_id:
           productos_db.remove(producto) 
           return {"mensaje":f"Producto con ID {producto_id} Eliminado con éxito!"}
    
    raise HTTPException(status_code=404, detail="Producto no encontrado")