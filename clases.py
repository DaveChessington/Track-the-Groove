
import datetime
import time
import pandas
import bcrypt

class Sucursal:
    """Clase que representa una sucursal de TTG"""
    def __init__(self,nombre,numero,direccion,id=None):
        self.id=id
        self.nombre=nombre.strip().lower()
        self.numero=numero
        self.direccion=direccion

        #self.lista_productos=[]#muestra productos que hay en la sucursal

    def __str__(self):
        return f'''"sucursal {self.nombre} ":{f"{self.direccion} {self.numero}"}'''

    def __eq__(self,other):
        
        return (self.id==other.id or other.id is None or self.id is None) and \
        self.nombre==other.nombre and \
        self.numero==other.numero and \
        self.direccion==other.direccion

class Categoria:
    """Clase que representa un genero musical o literario (#rock, pop, clasica, jazz, etc.)"""
    def __init__(self,categoria,id=None):
        self.id=id
        self.categoria=categoria.strip()
        self.lista_productos=[]
    
    def __str__(self):
        return f'''"Categoría":{self.categoria},\n"Productos":{self.lista_productos}'''
    
    def __eq__(self, value):
        return self.categoria== value.categoria

class Tipo:
    """Clase que representa un tipo o formato (libro,cd, cassette, vinilo, etc.)"""
    def __init__(self,tipo,id=None):
        self.id=id
        self.tipo=tipo.strip().lower()
        self.lista_productos=[]
    
    def __str__(self):
        return f'''"Tipo":{self.tipo},\n"Productos":{self.lista_productos}'''
    
    def __eq__(self, value):
        return self.tipo == value.tipo   

class Producto:
    """Clase que representa un producto en la tienda"""
    def __init__(self,codigo,titulo,autor_id:int,precio:float,fecha_lanzamiento,condicion,descripcion,categoria_id,tipo_id,imagen=None):
        self.codigo=codigo
        self.titulo=titulo
        self.autor_id=int(float(autor_id))
        self.precio=precio
        self.fecha_lanzamiento=fecha_lanzamiento.strftime("%d-%m-%Y") if type(fecha_lanzamiento)==pandas.Timestamp else fecha_lanzamiento
        self.condicion=condicion
        self.descripcion=descripcion

        self.categoria_id=int(categoria_id)
        self.tipo_id=int(tipo_id)
        #self.sucursal_id=sucursal_id
        #self.stock=stock
        self.imagen=imagen

    def __str__(self):
        return f'''"Título":{self.titulo},\n"Categoría":{self.categoria_id},\n"Tipo":{self.tipo_id},\n"Autor":{self.autor_id},\n"Fecha de lanzamiento":{self.fecha_lanzamiento},\n"Condición":{self.condicion},\n  "Precio":{self.precio},\n"Descripción":{self.descripcion}'''

    def __eq__(self, other):
        return self.titulo == other.titulo and self.autor_id == other.autor_id and self.fecha_lanzamiento == other.fecha_lanzamiento and self.precio == other.precio

class Autor:
    def __init__(self,autor,id=None):
        self.autor=autor.strip()
        self.id=id

    def __str__(self):
        return f"autor: {self.autor}"

class Registro:
    """Clase que representa un registro de movimiento de inventario  """
    def __init__(self,producto,sucursal,movimiento,fecha,stock:int,id=None):
        self.id=id
        self.producto=producto #id
        self.sucursal=sucursal #id
        self.movimiento=movimiento.strip().lower() 
        self.fecha=fecha
        self.stock=stock
        
    
    def formatear_fecha(self):
        
        dia,mes,año=self.fecha.split()[0].split("-")
        self.m_fecha=datetime.date(int(año),int(mes),int(dia))
        try:
            self.tiempo=time.strptime(self.fecha.split()[1],"%H:%M:%S")
        except:
            self.tiempo=None
        return self

    def __str__(self):
        return  f"id:{self.id}\nproducto:{self.producto}\nsucursal:{self.sucursal}\nmovimiento:{self.movimiento}\nfecha:{self.fecha}\nstock:{self.stock}"

def encriptar(contraseña):
    """
    Encripta una contraseña utilizando bcrypt.
    Retorna el hash como string (utf-8) para guardar en base de datos.
    """
    try:
        if isinstance(contraseña, bytes):
            password = contraseña  # ya es bytes
        else:
            password = contraseña.encode('utf-8')  # convertir a bytes

        salt = bcrypt.gensalt()
        hashed_password = bcrypt.hashpw(password, salt)
        
        return hashed_password.decode('utf-8')
    except Exception as ex:
        print(ex)

class Usuario:
    """Clase que representa un usuario en la base de datos"""
    def __init__(self,usuario,contrasena_plana=None,contrasena=None,id=None,nombre=None,fecha_registro=None,email=None,fecha_login=None):
        self.id=id
        self.nombre=nombre
        self.usuario=usuario
        self.contrasena_plana=contrasena_plana if contrasena_plana is not None else None
        self.contrasena=encriptar(self.contrasena_plana) if contrasena is None else contrasena 
        self.email=email
        self.fecha_registro=fecha_registro or datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        self.fecha_login=fecha_login
    
    def __str__(self):
        return f'''"id: {self.id} Usuario":{self.usuario},Nombre: {self.nombre},fecha de registro: {self.fecha_registro},email: {self.email}, ultimo login: {self.fecha_login}'''
    
    def __eq__(self, value):
        # Usamos value.contrasena_plana, que es la contraseña ingresada por el usuario
        if not hasattr(value, "contrasena_plana"):
            return False  # no se puede comparar si no tiene la contraseña en texto plano

        password_plana = value.contrasena_plana.encode('utf-8')
        hash_guardado = self.contrasena.encode('utf-8') if isinstance(self.contrasena, str) else self.contrasena

        return self.usuario == value.usuario and bcrypt.checkpw(password_plana, hash_guardado)

class InventarioProducto:
    """
    Representa el inventario actual de un producto en una sucursal específica.

    Atributos:
        producto (Producto): El producto asociado.
        sucursal (Sucursal): La sucursal donde se encuentra el producto.
        stock_total (int): La cantidad actual del producto disponible en esa sucursal.
    """
    def __init__(self,producto:Producto, sucursal:Sucursal,stock_total:int=0,id:int=None):
        self.producto=producto
        self.sucursal=sucursal
        self.stock_total=stock_total
        self.id=id

    def __eq__(self, other):
        return (
            isinstance(other, InventarioProducto) and
            self.producto.codigo == other.producto.codigo and
            self.sucursal.id == other.sucursal.id
        )
    
    def agregar_stock(self,cantidad:int):
        self.producto.stock+=cantidad

    def retirar_stock(self,cantidad:int):
        if cantidad > self.stock_total:
            raise ValueError("No hay suficiente stock para retirar")
        self.stock_total -= cantidad
        
    def __str__(self):
        return f'"Producto":{self.producto.titulo},\n"Sucursal":{self.sucursal.direccion},\n"Stock":{self.stock_total}'
    

lista_sucursales=[
    Sucursal("suc1","#143","calle Juárez col. Centro"),
    Sucursal("suc2","#144","calle Juárez col. Centro"),
    Sucursal("suc3","#145","calle Juárez col. Centro"),
    Sucursal("suc4","#146","calle Juárez col. Centro"),
    
]
lista_categorias=[
    Categoria("rock"),
    Categoria("pop"),
    Categoria("clásica"),
    Categoria("jazz"),
    Categoria("blues"),
    Categoria("country"),
    Categoria("electrónica"),
    Categoria("reggae"),
    Categoria("hip-hop"),
    Categoria("metal"),
    Categoria("punk"),
    Categoria("soul"),
    Categoria("funk"),
    Categoria("gospel"),
    Categoria("latino"),
    Categoria("indie"),
    Categoria("alternativa"),
    Categoria("folk"),
    Categoria("grunge"),

]
lista_tipos=[

    Tipo("libro"),
    Tipo("cd"),
    Tipo("cassette"),
    Tipo("vinilo"),
    Tipo("8-Track"),
    Tipo("Dvd"),
    Tipo("Blu-ray"),
    Tipo("laser disc"),
    Tipo("reel-to-reel"),

]



        