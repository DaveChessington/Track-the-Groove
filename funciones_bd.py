from clases import *

import sqlite3

#funciones de usuarios
def buscar_usuario(usuario:str)->Usuario:
    """
    Busca un usuario por su nombre de usuario
    """
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()

    cursor.execute("""SELECT * FROM Usuario where usuario=?""",(usuario,))
    row = cursor.fetchone()
    if row:
        conexion.commit()
        conexion.close()
        print(row)
        return Usuario(
            usuario=row[2],
            contrasena=row[3],
            id=row[0],
            nombre=row[1],
            email=row[4],
            fecha_registro=row[5],
            fecha_login=row[6]
        )
    conexion.commit()
    conexion.close()
    return None

def agregar_usuario(usuario:Usuario)->None:
    """
    Agrega un nuevo usuario a la base de datos.
    """
    # Aquí iría el código para agregar el usuario a la base de datos
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()

    if not buscar_usuario(usuario.usuario):    
        cursor.execute("""INSERT INTO Usuario(nombre,usuario,contrasena,email,fecha_registro,fecha_login) VALUES(?,?,?,?,?,?)""",
                       (usuario.nombre,usuario.usuario, usuario.contrasena,usuario.email,usuario.fecha_registro,usuario.fecha_login))
    conexion.commit()
    conexion.close()

def eliminar_usuario(usuario):
    """
    Busca un usuario por su nombre de usuario
    """
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()

    cursor.execute("""DELETE FROM Usuario where usuario=?""",(usuario,))

    conexion.commit()
    conexion.close()

def verificar_usuario(usuario:Usuario)->bool:
    """
    Verifica si el usuario y la contraseña son correctos.
    """
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()

    busqueda=buscar_usuario(usuario.usuario)
    if busqueda==usuario:
        conexion.commit()
        conexion.close()
        return True
    conexion.commit()
    conexion.close()
    return False
    
def actualizar_usuario(usuario:Usuario,nuevo_usuario=None):
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    if buscar_usuario(usuario.usuario):    
        cursor.execute("""UPDATE Usuario set 
                       nombre= COALESCE(?, nombre),
                       usuario= COALESCE(?,usuario),
                       contrasena= COALESCE(?,contrasena),
                       email= COALESCE(?,email),
                       fecha_login= COALESCE(?,fecha_login)
                       where usuario=?""",
                       (usuario.nombre, 
                        nuevo_usuario,
                        usuario.contrasena,
                        usuario.email,
                        usuario.fecha_login,
                        usuario.usuario))
    conexion.commit()
    conexion.close()

def listar_usuarios()->list[Usuario]:
    """
    Lista todos los usuarios de la base de datos.
    """
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()

    cursor.execute("""SELECT * FROM Usuario""")
    usuarios = [
        Usuario(
            usuario=row[2],
            contrasena=row[3],
            id=row[0],
            nombre=row[1],
            email=row[4],
            fecha_registro=row[5],
            fecha_login=row[6]
        )
        for row in cursor.fetchall()
    ]

    
    conexion.commit()
    conexion.close()
    
    return usuarios

def buscar_autor(id_autor)->Autor:
    """Buscar un autor en la base de datos por su id"""
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    cursor.execute("select * from Autor where id=?",(id_autor,))
    autor=cursor.fetchone()
    conexion.commit()
    conexion.close()
    try:
        autor=Autor(id=autor[0],autor=autor[1])
        return autor
    except Exception as ex:
        print(ex)


def existe_autor(autor,get_id:bool=False)->bool:
    """DEterminar si un autor existe basado en su nombre"""
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    cursor.execute("select * from Autor")
    autores=cursor.fetchall()
    existe=False
    for a in autores: 
        if autor.lower()==a[1].lower():
            existe=True
    conexion.commit()
    conexion.close()
    if existe:
        if get_id:
            return a[0]
        return True
    else:
        return False

def agregar_autor(autor:Autor):
    """Dar de Alta un autor en la base de datos"""
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    if not existe_autor(autor.autor):
        cursor.execute("insert into Autor(nombre) values(?)",(autor.autor,))
        conexion.commit()
    conexion.close()

def listar_autores()->list[Autor]:
    """Lista de autores dados de alta en la base de datos"""
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    autores=cursor.execute("select * from Autor")
    filas = cursor.fetchall()
    conexion.commit()
    conexion.close()
    return [Autor(id=fila[0], autor=fila[1]) for fila in filas]

def listar_autor(id_autor)->list[Producto]:
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    cursor.execute("select * from Producto where autor_id=?",(id_autor,))
    prods=cursor.fetchall()
    conexion.commit()
    conexion.close()
    return [Producto(codigo=prod[0],
                     titulo=prod[1],
                     autor_id=prod[2],
                     precio=prod[3],
                     fecha_lanzamiento=prod[4],
                     condicion=prod[5],
                     descripcion=prod[6],
                     categoria_id=prod[7],
                     tipo_id=prod[8],
                     imagen=prod[9]) for prod in prods]

def modificar_autor(autor:Autor):
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    cursor.execute("Update Autor set nombre=? where id=?",(autor.autor,autor.id))
    conexion.commit()
    conexion.close()

def eliminar_autor(id_autor):
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    cursor.execute("Delete from Autor where id=?",(id_autor,))
    conexion.commit()
    conexion.close()


usuario = Usuario(
    usuario="Admin",
    contrasena_plana="Admin",
    nombre="Admin",
    email="-"
)

agregar_usuario(usuario)
#eliminar_usuario("Admin")
#funciones tipo

def agregar_tipo(tipo:Tipo):
    """
    Agrega un nuevo tipo de producto a la base de datos.
    """
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    cursor.execute("INSERT INTO Tipo(nombre) VALUES(?)", (tipo.tipo,))
    conexion.commit()
    conexion.close()


def modificar_tipo(tipo:Tipo, nombre):
    """
    Modifica el nombre de un tipo de la base de datos
    """
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    
    cursor.execute("Update Tipo set nombre=COALESCE(?, nombre) where nombre=?", (nombre,tipo.tipo))
    conexion.commit()
    conexion.close()


def eliminar_tipo(id_tipo):
    """
    Elimina un tipo de producto de la base de datos.
    """
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    cursor.execute("delete from Tipo where id=?",(id_tipo,))
    conexion.commit()
    conexion.close()
    
def listar_tipos()->list[Tipo]:
    """
    Lista todos los tipos de productos de la base de datos.
    """
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    cursor.execute("select * from Tipo")
    lista=[Tipo(id=tipo[0],tipo=tipo[1])for tipo in cursor.fetchall()]
    conexion.commit()
    conexion.close()
    return lista

def listar_tipo(tipo_id)->list[Producto]:
    """
    Lista todos los productos de cierto tipo de la base de datos.
    """
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    cursor.execute("select * from Producto where tipo_id=?",(tipo_id,))
    prods=cursor.fetchall()
    conexion.close()
    return [Producto(codigo=prod[0],
                     titulo=prod[1],
                     autor_id=prod[2],
                     precio=prod[3],
                     fecha_lanzamiento=prod[4],
                     condicion=prod[5],
                     descripcion=prod[6],
                     categoria_id=prod[7],
                     tipo_id=prod[8],
                     imagen=prod[9]) for prod in prods]

def buscar_tipo(tipo_id)->str:
    """Recuperar el nombre del tipo"""
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    cursor.execute("select nombre from Tipo where id=?",(tipo_id,))
    tipo=cursor.fetchone()
    conexion.close()
    return tipo

def obtener_tipo(tipo)->str:
    """Recuperar el id del tipo"""
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    cursor.execute("select id from Tipo where nombre=?",(tipo,))
    tipo=cursor.fetchone()
    conexion.close()
    return tipo

def buscar_en_tipo(producto_id,tipo_id)->Producto:
    """
    Buscar un producto en un tipo
    """
    return next((Producto(codigo=prod[0],
                     titulo=prod[1],
                     autor_id=prod[2],
                     precio=prod[3],
                     fecha_lanzamiento=prod[4],
                     condicion=prod[5],
                     descripcion=prod[6],
                     categoria_id=prod[7],
                     tipo_id=prod[8],
                     imagen=prod[9])
                 for prod in listar_tipo(tipo_id) if prod[0] == producto_id), None)


#funciones categoria
def agregar_categoria(categoria:Categoria):
    """
    Agrega una nueva categoría a la base de datos.
    """
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    
    cursor.execute("INSERT INTO Categoria(nombre) VALUES(?)", (categoria.categoria,))
    conexion.commit()
    conexion.close()

def modificar_categoria(categoria:Categoria, nombre):
    """
    Modifica el nombre de una categoría de la base de datos
    """
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    
    cursor.execute("Update Categoria set nombre=COALESCE(?, nombre) where nombre=?", (nombre,categoria.categoria))
    conexion.commit()
    conexion.close()

def eliminar_categoria(categoria_id):
    """
    Elimina una categoría de la base de datos.
    """
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    cursor.execute("delete from Categoria where id=?",(categoria_id,))
    conexion.commit()
    conexion.close()

def listar_categorias()->list[Categoria]:
    """
    Lista todas las categorías de la base de datos.
    """
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    cursor.execute("select * from Categoria")
    cats=cursor.fetchall()
    conexion.close()
    return [Categoria(categoria=cat[1],id=cat[0]) for cat in cats]

def listar_categoria(categoria_id)->list[Producto]:
    """
    Lista de todos los productos pertenenciente a una categoría de la base de datos.
    """
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    cursor.execute("select * from Producto where categoria_id=?",(categoria_id,))
    prods=cursor.fetchall()
    conexion.close()
    return [Producto(codigo=prod[0],
                     titulo=prod[1],
                     autor_id=prod[2],
                     precio=prod[3],
                     fecha_lanzamiento=prod[4],
                     condicion=prod[5],
                     descripcion=prod[6],
                     categoria_id=prod[7],
                     tipo_id=prod[8],
                     imagen=prod[9])
                       for prod in prods]

def buscar_categoria(categoria_id)->str:
    """Recuperar el nombre de la categoria"""
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    cursor.execute("select nombre from Categoria where id=?",(categoria_id,))
    categoria=cursor.fetchone()
    conexion.close()
    return categoria

def obtener_categoria(categoria)->str:
    """Recuperar el id de categoria"""
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    cursor.execute("select id from Categoria where nombre=?",(categoria,))
    tipo=cursor.fetchone()
    conexion.close()
    return tipo

def buscar_en_categoria(producto_codigo,categoria_id)->Producto:
    """
    Buscar un producto en categoria
    """
    return next((Producto(codigo=prod[0],
                     titulo=prod[1],
                     autor_id=prod[2],
                     precio=prod[3],
                     fecha_lanzamiento=prod[4],
                     condicion=prod[5],
                     descripcion=prod[6],
                     categoria_id=prod[7],
                     tipo_id=prod[8],
                     imagen=prod[9]) for prod in listar_categoria(categoria_id) if prod[0] == producto_codigo), None)


#funciones de sucursales

def agregar_sucursal(sucursal:Sucursal):
    """
    Agrega una nueva tienda a la base de datos.
    """
    # Aquí iría el código para agregar la tienda a la base de datos
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    cursor.execute("insert into sucursal(nombre,numero,direccion) values(?,?,?)",(sucursal.nombre,sucursal.numero,sucursal.direccion))
    conexion.commit()
    conexion.close()

def modificar_sucursal(sucursal:Sucursal):
    """
    Modifica la dirección de una tienda en la base de datos.
    """
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    cursor.execute("""
    UPDATE sucursal
        SET 
        nombre = COALESCE(?, nombre),  
        numero = COALESCE(?, numero),
        direccion = COALESCE(?, direccion)
        WHERE id = ?;            
    """,(sucursal.nombre,sucursal.numero,sucursal.direccion,sucursal.id))#usando COALESCE para no modificar si el valor es None
    conexion.commit()
    conexion.close()

def buscar_sucursal(sucursal_id:int)->Sucursal:
    """
    Busca una sucursal por su ID.
    """
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    cursor.execute("select * from Sucursal where id=?",(sucursal_id,))
    sucursal=cursor.fetchone()
    conexion.close()
    return Sucursal(id=sucursal[0],nombre=sucursal[1],numero=sucursal[2],direccion=sucursal[3]) if sucursal else None

def eliminar_sucursal(sucursal_id:int):
    """
    Elimina una tienda de la base de datos.
    """
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    cursor.execute("delete from Sucursal where id=?",(sucursal_id,))

    conexion.commit()
    conexion.close()

def listar_sucursales()->list[Sucursal]:
    """
    Lista de todas las sucursales de la base de datos.
    """
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    sucursales =cursor.execute("select * from Sucursal")
    return [Sucursal(id=suc[0],nombre=suc[1],numero=suc[2],direccion=suc[3]) for suc in sucursales]

def listar_sucursal(sucursal_id)->list[Producto]:
    """
    Lista de todos los productos pertenenciente a una sucursal de la base de datos.
    """
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    productos=cursor.execute("select * from Producto where id=?",(sucursal_id,))
    conexion.close()
    return [Producto(codigo=prod[0],
                     titulo=prod[1],
                     autor_id=prod[2],
                     precio=prod[3],
                     fecha_lanzamiento=prod[4],
                     condicion=prod[5],
                     descripcion=prod[6],
                     categoria_id=prod[7],
                     tipo_id=prod[8],
                     imagen=prod[9]) for prod in productos]

def buscar_en_sucursal(producto_codigo,sucursal_id)->Producto:
    """
    Buscar un producto en sucursal
    """
    return next((prod for prod in listar_sucursal(sucursal_id) if prod.codigo==producto_codigo),None)

#funciones de productos
def agregar_producto(producto:Producto):
    """
    Agrega un nuevo producto a la base de datos.
    """
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    cursor.execute("""
    INSERT INTO Producto(codigo, titulo, autor_id, precio, fecha, condicion, descripcion, categoria_id, tipo_id, imagen)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
""", (
    producto.codigo, producto.titulo, producto.autor_id, producto.precio,
    producto.fecha_lanzamiento, producto.condicion, producto.descripcion,
    producto.categoria_id, producto.tipo_id, producto.imagen
))

    conexion.commit()
    conexion.close()

def modificar_producto(producto:Producto):
    """
    Modificar producto existente en la base de datos
    """
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    cursor.execute("""Update Producto
        SET 
        titulo = COALESCE(?, titulo),  
        autor_id = COALESCE(?, autor_id),
        precio = COALESCE(?,precio),
        fecha = COALESCE(?, fecha),
        condicion = COALESCE(?, condicion),
        descripcion = ?,      
        categoria_id = COALESCE(?, categoria_id),
        tipo_id = COALESCE(?, tipo_id ),
        imagen = ?
        WHERE codigo = ?;            
    """,(producto.titulo,producto.autor_id,producto.precio,producto.fecha_lanzamiento,producto.condicion,producto.descripcion,producto.categoria_id,producto.tipo_id,producto.imagen,producto.codigo))
    conexion.commit()
    conexion.close()

def eliminar_producto(producto_codigo):
    """
    Eliminar producto
    """
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    cursor.execute("delete from Producto where codigo=?",(producto_codigo,))
    conexion.commit()
    conexion.close()

def listar_productos()->list[Producto]:
    """
    Lista de todos los productos de la base de datos.
    """
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    cursor.execute("select * from Producto")
    prods=cursor.fetchall()
    conexion.commit()
    conexion.close()
    return [Producto(codigo=prod[0],
                     titulo=prod[1],
                     autor_id=prod[2],
                     precio=prod[3],
                     fecha_lanzamiento=prod[4],
                     condicion=prod[5],
                     descripcion=prod[6],
                     categoria_id=prod[7],
                     tipo_id=prod[8],
                     imagen=prod[9]) for prod in prods]

def buscar_producto(codigo)->Producto:
    """
    Buscar producto por código
    """
    listar_productos()
    busqueda=next((prod for prod in listar_productos() if codigo==prod.codigo),None)
    return busqueda

def registrar_productos(registro:Registro):
    """
    REgistra movimientos con productos y actualiza el inventario de ese producto en la sucursal indicada
    """
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    cursor.execute(
    "INSERT INTO Registro (producto_codigo, sucursal_id, movimiento, fecha, stock) VALUES (?, ?, ?, ?, ?)",
    (registro.producto, registro.sucursal, registro.movimiento, registro.fecha, registro.stock)
    )
    #actualizar tabla de inventario producto
    cursor.execute("select * from Inventario_producto where producto_codigo=? AND sucursal_id=?",(registro.producto,registro.sucursal))
    try:
        inventario_producto=cursor.fetchone()
        inventario=InventarioProducto(inventario_producto[1],inventario_producto[2],inventario_producto[3],inventario_producto[0])
    except:
        inventario=None

    if inventario==None:#verificar que no exista inventario de este producto para crearlo
        if registro.movimiento.strip().lower()=="venta":
            conexion.close()
            raise Exception("No se puede vender un producto que no tiene stock en la sucursal")
        cursor.execute("insert into Inventario_Producto(producto_codigo,sucursal_id,stock_total) values(?,?,?)",(registro.producto,registro.sucursal,registro.stock))

    elif registro.movimiento.strip().lower()=="venta":
        if registro.stock>inventario.stock_total:
            conexion.close()
            raise Exception("La cantidad del registro no puede ser mayor al stock total del inventario del producto")
        cursor.execute("update Inventario_Producto set stock_total=? where id=?",(inventario.stock_total-registro.stock,inventario.id))

    elif registro.movimiento.strip().lower()=="entrada":
        cursor.execute("update Inventario_Producto set stock_total=? where id=?",(inventario.stock_total+registro.stock,inventario.id))
    print("Producto agregado")
    conexion.commit()
    conexion.close()
    

def listar_movimientos()->list[Registro]:
    """
    Listar movimientos de registros de entradas y salidas
    """
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    cursor.execute("select * from Registro")
    registros=cursor.fetchall()
    conexion.commit()
    conexion.close()
    return [Registro(*reg[1:],id=reg[0]) for reg in registros]


def inventarios_productos()->list[InventarioProducto]:
    """
    inventario de todos los productos en cada tienda
    """
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    cursor.execute("select * from Inventario_Producto")
    inventarios=cursor.fetchall()
    conexion.commit()
    conexion.close()
    return [InventarioProducto(*inv[1:], id=inv[0]) for inv in inventarios]

def inventario_sucursal(sucursal_id)->list[InventarioProducto]:
    """
    Inventario de productos en una sucursal
    """
    return [inv for inv in inventarios_productos() if inv.sucursal==sucursal_id]


def inventarios_producto(producto_codigo)->list[InventarioProducto]:
    """
    inventario de un producto especifico en cada tienda
    """
    return [inv for inv in inventarios_productos() if inv.producto==producto_codigo]

def inventario_producto(producto_codigo,sucursal_id)->InventarioProducto:
    """
    inventario de un producto en una tienda
    """
    return [inv for inv in inventarios_productos() if inv.producto==producto_codigo and inv.sucursal==sucursal_id]


def eliminar_registro(id_registro):
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    cursor.execute("DELETE from Registro where id=?",(id_registro,))
    conexion.commit()
    conexion.close()

def eliminar_inventario(id_inventario):
    conexion=sqlite3.connect("TTG_DB.db")
    cursor=conexion.cursor()
    cursor.execute("DELETE from Inventario_Producto where id=?",(id_inventario,))
    conexion.commit()
    conexion.close()

#eliminar_inventario(2)
#eliminar_registro(2)
#eliminar_registro(3)
#eliminar_registro(4)
#reg=Registro("001",1,"venta","21-07-2025",4)
#registrar_productos(reg)
