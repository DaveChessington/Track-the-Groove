import pandas as pd
import clases as cl
import funciones_bd as bd
import random
from datetime import *

import pandas as pd
import wikipediaapi
import requests

TTG=pd.read_excel("TTG_ej.xlsx", sheet_name=None)
print(TTG.keys())
#print(TTG)

df_autores = TTG["Autores"].drop(labels=["id"],axis=1)
df_productos = TTG["Productos"].drop(labels=["Autor","categoría","tipo"],axis=1)
df_categorias=TTG["Categorías"].drop(labels=["id"],axis=1)
df_tipos=TTG["Tipos y Formatos"].drop(labels=["id"],axis=1)
df_sucursales=TTG["Sucursales"].drop(labels=["id"],axis=1)


for t in df_autores.itertuples():
    autor=cl.Autor(t[1])
    bd.agregar_autor(autor)

for t in df_tipos.itertuples():
    tipo=cl.Tipo(t[1])
    bd.agregar_tipo(tipo)

for t in df_categorias.itertuples():
    cat=cl.Categoria(t[1])
    bd.agregar_categoria(cat)

for t in df_sucursales.itertuples():
    suc=cl.Sucursal(*t[1:])
    bd.agregar_sucursal(suc)

for p in df_productos.itertuples():
    prod=cl.Producto(*p[1:])
    bd.agregar_producto(prod)


movimientos = ["entrada", "venta"]

def random_datetime(start_year=2017):
    start = datetime(start_year, 1, 1, 0, 0, 0)
    end = datetime.now()
    delta = end - start
    random_seconds = random.randint(0, int(delta.total_seconds()))
    return (start + timedelta(seconds=random_seconds)).strftime("%d-%m-%Y %H:%M:%S")

registros = []

for i in range(500):
    producto = random.choice(bd.listar_productos())  # uno de los productos creados
    sucursal = random.choice(bd.listar_sucursales())  # una sucursal de la lista
    movimiento = random.choice(movimientos)
    fecha = random_datetime()
    stock = random.randint(1, 50)

    registro = cl.Registro(
        producto=producto.codigo,   # solo el código del producto
        sucursal=sucursal.id,       # id de la sucursal
        movimiento=movimiento,
        fecha=fecha,
        stock=stock,
        id=None
    )
    registros.append(registro)

[print(registro) for registro in registros]

for reg in registros:
    try:
        bd.registrar_productos(reg)
    except Exception as ex:
        reg.movimiento="entrada"
        bd.registrar_productos(reg)

