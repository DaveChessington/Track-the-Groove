from clases import *
#import funciones_bd as bd
from datetime import date
import random
from datetime import datetime, timedelta
import flet as ft
import pandas as pd

"""
sucursales = [
    Sucursal("Centro Histórico", "#001", "Av. Madero 123, Centro, CDMX"),
    Sucursal("Polanco", "#002", "Av. Presidente Masaryk 456, Polanco, CDMX"),
    Sucursal("Condesa", "#003", "Calle Amsterdam 321, Condesa, CDMX"),
    Sucursal("Santa Fe", "#004", "Prolongación Vasco de Quiroga 101, Santa Fe, CDMX"),
    Sucursal("Coyoacán", "#005", "Miguel Ángel de Quevedo 678, Coyoacán, CDMX"),
    Sucursal("Tlalpan", "#006", "Insurgentes Sur 765, Tlalpan, CDMX"),
    Sucursal("Satélite", "#007", "Periférico Blvd. Manuel Ávila Camacho 1123, Naucalpan"),
    Sucursal("Guadalajara Centro", "#008", "Av. Juárez 400, Guadalajara, JAL"),
    Sucursal("Monterrey Sur", "#009", "Av. Revolución 987, Monterrey, NL"),
    Sucursal("Mérida Norte", "#010", "Calle 60 1200, Mérida, YUC"),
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
productos = [
    Producto(
        codigo="BEA001",
        titulo="Abbey Road",
        autor="The Beatles",
        precio=299.99,
        fecha_lanzamiento="26-09-1969",
        condicion="nuevo",
        descripcion="Último álbum grabado por The Beatles con clásicos como 'Come Together'.",
        categoria_id=1,  # rock
        tipo_id=4,       # vinilo
        imagen="abbey_road.jpg"
    ),
    Producto(
        codigo="BEA002",
        titulo="Sgt. Pepper's Lonely Hearts Club Band",
        autor="The Beatles",
        precio=279.50,
        fecha_lanzamiento="01-06-1967",
        condicion="usado",
        descripcion="Álbum innovador que marcó un antes y después en la música rock.",
        categoria_id=1,
        tipo_id=3,       # cassette
        imagen="sgt_pepper.jpg"
    ),
    Producto(
        codigo="BEA003",
        titulo="Revolver",
        autor="The Beatles",
        precio=249.00,
        fecha_lanzamiento="05-08-1966",
        condicion="nuevo",
        descripcion="Álbum psicodélico con temas como 'Eleanor Rigby' y 'Tomorrow Never Knows'.",
        categoria_id=1,
        tipo_id=9,       # reel-to-reel
        imagen="revolver.jpg"
    ),
    Producto(
        codigo="QUE001",
        titulo="A Night at the Opera",
        autor="Queen",
        precio=269.99,
        fecha_lanzamiento="21-11-1975",
        condicion="nuevo",
        descripcion="Incluye la icónica 'Bohemian Rhapsody'.",
        categoria_id=1,
        tipo_id=2,       # cd
        imagen="night_opera.jpg"
    ),
    Producto(
        codigo="QUE002",
        titulo="The Game",
        autor="Queen",
        precio=239.00,
        fecha_lanzamiento="30-06-1980",
        condicion="usado",
        descripcion="Con los hits 'Another One Bites the Dust' y 'Crazy Little Thing Called Love'.",
        categoria_id=1,
        tipo_id=4,       # vinilo
        imagen="the_game.jpg"
    ),
    Producto(
        codigo="QUE003",
        titulo="Innuendo",
        autor="Queen",
        precio=199.99,
        fecha_lanzamiento="05-02-1991",
        condicion="nuevo",
        descripcion="El último álbum lanzado en vida por Freddie Mercury.",
        categoria_id=1,
        tipo_id=6,       # dvd
        imagen="innuendo.jpg"
    ),
    Producto(
        codigo="CLA001",
        titulo="Beethoven: Symphony No. 9",
        autor="Ludwig van Beethoven",
        precio=189.00,
        fecha_lanzamiento="07-05-1824",
        condicion="nuevo",
        descripcion="Obra maestra de la música clásica con la famosa 'Oda a la Alegría'.",
        categoria_id=3,  # clásica
        tipo_id=4,
        imagen="beethoven9.jpg"
    ),
    Producto(
        codigo="CLA002",
        titulo="The Four Seasons",
        autor="Antonio Vivaldi",
        precio=159.00,
        fecha_lanzamiento="01-01-1725",
        condicion="nuevo",
        descripcion="Conciertos para violín que representan las estaciones del año.",
        categoria_id=3,
        tipo_id=1,       # libro (partitura)
        imagen="four_seasons.jpg"
    ),
    Producto(
        codigo="CLA003",
        titulo="Mozart: Requiem",
        autor="Wolfgang Amadeus Mozart",
        precio=199.99,
        fecha_lanzamiento="05-12-1791",
        condicion="usado",
        descripcion="Requiem inacabado que representa una de sus obras más intensas.",
        categoria_id=3,
        tipo_id=7,       # blu-ray
        imagen="requiem.jpg"
    ),
    Producto(
        codigo="CLA004",
        titulo="Pink Floyd – The Dark Side of the Moon",
        autor="Pink Floyd",
        precio=299.00,
        fecha_lanzamiento="01-03-1973",
        condicion="nuevo",
        descripcion="Álbum legendario con influencias del rock progresivo.",
        categoria_id=1,  # rock
        tipo_id=4,
        imagen="dark_side.jpg"
    )
]

for suc in sucursales:
    bd.agregar_sucursal(suc)

for cat in lista_categorias:
    bd.agregar_categoria(cat)

for tipo in lista_tipos:
    bd.agregar_tipo(tipo)
    
for prod in productos:
    bd.agregar_producto(prod)    

# Ejemplo para escoger productos y sucursales existentes
# productos y lista_sucursales deben estar definidos, por ejemplo los productos que generamos arriba y las sucursales que mencionaste

movimientos = ["entrada", "venta"]

def random_datetime(start_year=2019):
    start = datetime(start_year, 1, 1, 0, 0, 0)
    end = datetime.now()
    delta = end - start
    random_seconds = random.randint(0, int(delta.total_seconds()))
    return (start + timedelta(seconds=random_seconds)).strftime("%d-%m-%Y %H:%M:%S")

registros = []

for i in range(30):
    producto = random.choice(bd.listar_productos())  # uno de los productos creados
    sucursal = random.choice(bd.listar_sucursales())  # una sucursal de la lista
    movimiento = random.choice(movimientos)
    fecha = random_datetime()
    stock = random.randint(1, 50)

    registro = Registro(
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
    bd.registrar_productos(reg)"""
'''
TTG=pd.read_excel("TTG_ej.xlsx", sheet_name=None)
print(TTG.keys())
#print(TTG)

df_autores = TTG["Autores"].drop(labels=["id"],axis=1)
df_productos = TTG["Productos"]
df_categorias=TTG["Categorías"].drop(labels=["id"],axis=1)
df_tipos=TTG["Tipos y Formatos"].drop(labels=["id"],axis=1)
df_sucursales=TTG["Sucursales"].drop(labels=["id"],axis=1)

for e in df_tipos.itertuples():
    print(e[1]) 
'''
"""
import pandas as pd

# Create a Pandas Timestamp object
ts = pd.Timestamp('2024-07-23 10:30:00')

# Convert to a Python datetime object
dt_obj = ts.to_pydatetime()

print(type(ts))
print(type(dt_obj))
print(ts.strftime("%d-%m-%Y"))


def main(page: ft.Page):
    page.title = "Rotar Texto en Flet"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    rotated_text = ft.Text(
        "Texto Rotado",
        style=ft.TextStyle(size=30),
        rotate=ft.transform.Rotate(angle=-1), # Rotación en radianes
    )

    page.add(rotated_text)

    def rotate_text_function(e):
        rotated_text.rotate.angle = float(e.control.value) * 3.14159 / 1_000 # Convierte a radianes
        page.update()
        
    page.add(
        ft.TextField(
            label="Grados de rotación",
            on_change=rotate_text_function,
            value="200"
        )
    )
"""
"""
import pandas as pd
import requests
from bs4 import BeautifulSoup
import urllib.parse
import time

# Leer tu archivo Excel
df=pd.read_excel("TTG_ej.xlsx", sheet_name=None)

# Asegúrate de que tienes columnas: "Titulo" y "Autor"
df["imagen"] = ""

# Función para buscar imágenes en Bing
def buscar_imagen_bing(album, artista):
    query = urllib.parse.quote(f"{album} {artista} album cover")
    url = f"https://www.bing.com/images/search?q={query}&form=HDRSC2"
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, "html.parser")
        img_tags = soup.find_all("a", class_="iusc")
        if img_tags:
            # Extraer la URL de la imagen del primer resultado
            m_json = img_tags[0].get("m")
            start = m_json.find('"murl":"') + len('"murl":"')
            end = m_json.find('"', start)
            img_url = m_json[start:end]
            return img_url
        else:
            return ""
    except Exception as e:
        print(f"Error al buscar '{album} - {artista}': {e}")
        return ""

# Iterar sobre cada fila del archivo
for i, row in df.iterrows():
    titulo = row["Titulo"]
    autor = row["Autor"]
    url_img = buscar_imagen_bing(titulo, autor)
    df.at[i, "imagen"] = url_img
    print(f"[{i+1}] {titulo} - Imagen encontrada.")
    time.sleep(1.5)  # espera para evitar bloqueo

# Guardar el resultado
df.to_excel("albumes_con_imagenes.xlsx", index=False)
print("✅ Archivo actualizado con links de imágenes.")

"""
"""
import flet as ft
import math 

class State:
    toggle = True


s = State()


def main(page: ft.Page):
    data_1 = [
        ft.LineChartData(
            data_points=[
               ft.LineChartDataPoint(p,math.sin(p)) for p in range(10)
            ],
            color=ft.Colors.CYAN,
            stroke_width=8,
            curved=True,
            stroke_cap_round=True,
        ),
    ]


    chart = ft.LineChart(
        data_series=data_1,
        border=ft.Border(
            bottom=ft.BorderSide(4, ft.Colors.with_opacity(0.5, ft.Colors.ON_SURFACE))
        ),
        bottom_axis=ft.ChartAxis(),
        tooltip_bgcolor=ft.Colors.with_opacity(0.8, ft.Colors.BLUE_GREY),
        animate=5000,
        expand=True,
        max_x=9,
        max_y=1
    )

    

    page.add(chart)


ft.app(main)"""



'''import flet as ft
from abc import ABC, abstractmethod

# ---- Clases base ----

class Persona(ABC):
    def __init__(self, nombre, ap_paterno, ap_materno, edad, sexo, fecha_nacimiento):
        self.nombre = nombre
        self.ap_paterno = ap_paterno
        self.ap_materno = ap_materno
        self.edad = edad
        self.sexo = sexo
        self.fecha_nacimiento = fecha_nacimiento

    @abstractmethod
    def mostrar_info(self):
        pass


class Empresa:
    def __init__(self, nombre_empresa, giro):
        self.nombre_empresa = nombre_empresa
        self.giro = giro


class Departamento:
    def __init__(self, nombre_departamento, clave_departamento):
        self.nombre_departamento = nombre_departamento
        self.clave_departamento = clave_departamento


class Puesto:
    def __init__(self, nombre_puesto, pago_por_hora):
        self.nombre_puesto = nombre_puesto
        self.pago_por_hora = float(pago_por_hora)


# ---- Clase principal con herencia múltiple ----

class Empleado(Persona, Empresa, Departamento, Puesto):
    def __init__(self, clave_empleado, nombre, ap_paterno, ap_materno, edad, sexo, fecha_nacimiento,
                 nombre_empresa, giro, fecha_ingreso,
                 nombre_departamento, clave_departamento,
                 nombre_puesto, pago_por_hora,
                 hora_entrada, hora_salida, horas_trabajadas):

        Persona.__init__(self, nombre, ap_paterno, ap_materno, edad, sexo, fecha_nacimiento)
        Empresa.__init__(self, nombre_empresa, giro)
        Departamento.__init__(self, nombre_departamento, clave_departamento)
        Puesto.__init__(self, nombre_puesto, pago_por_hora)

        self.clave_empleado = clave_empleado
        self.fecha_ingreso = fecha_ingreso
        self.hora_entrada = hora_entrada
        self.hora_salida = hora_salida
        self.horas_trabajadas = float(horas_trabajadas)

    def calcular_nomina(self):
        horas_normales = min(self.horas_trabajadas, 40)
        horas_extras = max(self.horas_trabajadas - 40, 0)
        sueldo_normal = horas_normales * self.pago_por_hora
        sueldo_extra = horas_extras * self.pago_por_hora * 1.5
        sueldo_neto = sueldo_normal + sueldo_extra
        return horas_extras, sueldo_normal, sueldo_neto

    def mostrar_info(self):
        return f"{self.nombre} {self.ap_paterno} ({self.nombre_puesto})"


# ---- Lista global para empleados ----
empleados = []

# ---- Interfaz gráfica Flet ----

def main(page: ft.Page):
    page.title = "Gestor de Nómina"
    page.window_width = 800
    page.window_height = 600

    def show_menu(e):
        page.clean()
        page.add(menu)

    def capturar_empleado(e):
        page.clean()

        # Campos de entrada
        inputs = {
            "clave_empleado": ft.TextField(label="Clave del Empleado"),
            "nombre": ft.TextField(label="Nombre"),
            "ap_paterno": ft.TextField(label="Apellido Paterno"),
            "ap_materno": ft.TextField(label="Apellido Materno"),
            "edad": ft.TextField(label="Edad"),
            "sexo": ft.TextField(label="Sexo"),
            "fecha_nacimiento": ft.TextField(label="Fecha de nacimiento"),
            "nombre_empresa": ft.TextField(label="Nombre de la empresa"),
            "giro": ft.TextField(label="Giro de la empresa"),
            "fecha_ingreso": ft.TextField(label="Fecha de ingreso"),
            "nombre_departamento": ft.TextField(label="Departamento"),
            "clave_departamento": ft.TextField(label="Clave del departamento"),
            "nombre_puesto": ft.TextField(label="Puesto"),
            "pago_por_hora": ft.TextField(label="Pago por hora"),
            "hora_entrada": ft.TextField(label="Hora de entrada"),
            "hora_salida": ft.TextField(label="Hora de salida"),
            "horas_trabajadas": ft.TextField(label="Horas trabajadas"),
        }

        def guardar_empleado(e):
            datos = {k: v.value for k, v in inputs.items()}
            empleado = Empleado(**datos)
            empleados.append(empleado)
            page.snack_bar = ft.SnackBar(ft.Text("Empleado guardado correctamente"))
            page.snack_bar.open = True
            page.update()
            show_menu(None)

        page.add(
            ft.Column(
                list(inputs.values()) + [
                    ft.ElevatedButton("Guardar Empleado", on_click=guardar_empleado),
                    ft.ElevatedButton("Volver al Menú", on_click=show_menu),
                ],
                scroll=ft.ScrollMode.AUTO,
                expand=True
            )
        )

    def ver_empleados(e):
        page.clean()

        lista = ft.Column()

        for emp in empleados:
            horas_extras, sueldo_normal, sueldo_neto = emp.calcular_nomina()
            lista.controls.append(
                ft.Text(f"{emp.mostrar_info()} | Sueldo: ${sueldo_neto:.2f} | Horas extras: {horas_extras}")
            )

        page.add(
            lista,
            ft.ElevatedButton("Volver al Menú", on_click=show_menu),
        )

    def ver_jerarquia(e):
        page.clean()
        jerarquia = """
        Clase Persona:
            - nombre
            - ap_paterno
            - ap_materno
            - edad
            - sexo
            - fecha_nacimiento

        Clase Empresa:
            - nombre_empresa
            - giro

        Clase Departamento:
            - nombre_departamento
            - clave_departamento

        Clase Puesto:
            - nombre_puesto
            - pago_por_hora

        Clase Empleado (Herencia múltiple):
            - Clave empleado
            - Fecha ingreso
            - Hora entrada/salida
            - Horas trabajadas
        """
        page.add(ft.Text(jerarquia, selectable=True), ft.ElevatedButton("Volver al Menú", on_click=show_menu))

    # ---- Menú principal ----
    menu = ft.Column([
        ft.Text("Menú Principal", style="headlineMedium"),
        ft.ElevatedButton("1. Capturar Empleados", on_click=capturar_empleado),
        ft.ElevatedButton("2. Ver Empleados", on_click=ver_empleados),
        ft.ElevatedButton("3. Ver Jerarquía de Clases", on_click=ver_jerarquia),
        ft.ElevatedButton("4. Salir", on_click=lambda e: page.window_close())
    ])

    show_menu(None)

# Ejecutar Flet
ft.app(target=main)'''

import matplotlib.pyplot as plt

# Example plot
x = [1, 2, 3, 4, 5]
y = [2, 5, 7, 1, 6]
plt.plot(x, y, marker='o')
plt.title("Example Graph")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")

# Save the figure
plt.savefig("my_graph.png", dpi=300, bbox_inches='tight')  # PNG file
plt.savefig("my_graph.pdf")  # PDF file

plt.show()