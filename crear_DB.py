import sqlite3 as sql

conexion=sql.connect("TTG_DB.db")
conexion.execute("PRAGMA foreign_keys = ON") #Habilitar claves foráneas
cursor=conexion.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS Autor (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS Categoria (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS Tipo (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS Producto (
        codigo TEXT PRIMARY KEY,
        titulo TEXT NOT NULL,
        autor_id INTEGER NOT NULL,
        precio REAL NOT NULL,
        fecha TEXT NOT NULL,
        condicion TEXT,
        descripcion TEXT,
        categoria_id INTEGER NOT NULL,
        tipo_id INTEGER NOT NULL,
        imagen TEXT,
        FOREIGN KEY (autor_id) REFERENCES Autor(id),
        FOREIGN KEY (categoria_id) REFERENCES Categoria(id),
        FOREIGN KEY (tipo_id) REFERENCES Tipo(id)
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS Sucursal (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        numero TEXT NOT NULL,
        direccion TEXT NOT NULL
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS Inventario_Producto (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        producto_codigo TEXT NOT NULL,
        sucursal_id INTEGER NOT NULL,
        stock_total INTEGER NOT NULL,
        FOREIGN KEY (producto_codigo) REFERENCES Producto(codigo),
        FOREIGN KEY (sucursal_id) REFERENCES Sucursal(id)
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS Registro (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        producto_codigo TEXT NOT NULL,
        sucursal_id INTEGER NOT NULL,
        movimiento TEXT NOT NULL,
        fecha TEXT NOT NULL,
        stock INTEGER NOT NULL,
        FOREIGN KEY (producto_codigo) REFERENCES Producto(codigo),
        FOREIGN KEY (sucursal_id) REFERENCES Sucursal(id)
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS Usuario (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        usuario TEXT NOT NULL,
        contrasena TEXT NOT NULL,
        email TEXT NOT NULL,
        fecha_registro TEXT DEFAULT CURRENT_TIMESTAMP,
        fecha_login TEXT
    )
""")

conexion.commit()
conexion.close()
