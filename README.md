# Práctica - API de Gestión de Productos

**Objetivo:** Crear una API REST para gestionar un inventario de productos escolares o tecnológicos.

### 1. Modelo de Datos (`Producto`)

| Campo    | Tipo                                | Descripción                    |
|----------|-------------------------------------|--------------------------------|
| `id`     | Entero (`int`, autoincremental)     | Identificador único            |
| `nombre` | Cadena de texto (`string`)          | Nombre del producto            |
| `precio` | Número decimal (`float`)            | Precio del producto            |
| `stock`  | Entero (`int`)                      | Cantidad disponible            |

### 2. Endpoints a implementar

| Método   | Ruta                       | Descripción                                                                                 |
|----------|----------------------------|---------------------------------------------------------------------------------------------|
| `GET`    | `/`                        | Mensaje introductorio.                                                                      |
| `POST`   | `/productos`               | Crear un producto (generando el ID automáticamente).                                        |
| `GET`    | `/productos`               | Listar todos los productos.                                                                 |
| `GET`    | `/productos/{producto_id}` | Buscar un producto por ID (lanzar error 404 si no existe).                                  |
| `PUT`    | `/productos/{producto_id}` | Actualizar el nombre, precio y stock de un producto existente, lanzar error 404 si no existe|
| `DELETE` | `/productos/{producto_id}` | Eliminar el producto (lanzar error 404 si no existe).                                       |
