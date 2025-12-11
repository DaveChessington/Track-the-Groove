import flet as ft
import funciones_bd as bd
import datetime as dt
from clases import *
import time

def interfaz_productos(page:ft.Page):
    #page.scroll="auto"

    loading = ft.Container(
    content=ft.Column(
        [ft.ProgressRing()],
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    ),
    expand=True,
    alignment=ft.alignment.center,
)
    # ft.ProgressBar(width=400)
    def consultas():
        def calendario(e):
            dia, mes, año = txt_fecha_lanzamiento.value.split("-")
            page.open(
                ft.DatePicker(
                    first_date=dt.datetime(year=1900, month=10, day=1),
                    last_date=dt.datetime(year=2050, month=10, day=1),
                    value=dt.date(int(año), int(mes), int(dia)),
                    on_change=lambda e: (
                        setattr(txt_fecha_lanzamiento, "value", e.control.value.strftime('%d-%m-%Y')),
                        page.update()
                    )
                )
            )

        def elegir_producto(e):
            page.add(loading)
            txt_titulo.disabled = False
            txt_autor.disabled = False
            txt_precio.disabled = False
            txt_fecha_lanzamiento.disabled = False
            txt_condicion.disabled = False
            txt_descripcion.disabled = False
            txt_imagen.disabled = False
            txt_categoria.disabled = False
            txt_tipo.disabled = False
            modificar.disabled = False
            eliminar.disabled = False

            global id
            global prod
            id, *prod = txt_codigo.value.split(":")
            print(id,prod)
            producto = bd.buscar_producto(id)
            autor=bd.buscar_autor(producto.autor_id)
            txt_titulo.value = producto.titulo
            try:
                txt_autor.value = f"{autor.id}:{autor.autor}"
            except:
                txt_autor.value=None
            txt_precio.value = producto.precio
            txt_fecha_lanzamiento.value = producto.fecha_lanzamiento
            txt_condicion.value = producto.condicion
            txt_descripcion.value = producto.descripcion
            txt_imagen.value = producto.imagen
            txt_categoria.value = f"{producto.categoria_id}:{bd.buscar_categoria(producto.categoria_id)[0]}"
            txt_tipo.value = f"{producto.tipo_id}:{bd.buscar_tipo(producto.tipo_id)[0]}"
            print(f"{producto.categoria_id}:{bd.buscar_categoria(producto.categoria_id)}")
            print(f"{producto.tipo_id}:{bd.buscar_tipo(producto.tipo_id)}")
            imagen.src = producto.imagen if producto.imagen else "seleccion.png"
            page.remove(loading)
            page.update()
            
        def modificar_producto(e):
            page.add(loading)
            try:
                moded = Producto(
                    codigo=txt_codigo.value.split(":")[0],
                    titulo=txt_titulo.value,
                    autor_id=int(txt_autor.value.split(":")[0]),
                    precio=float(txt_precio.value),
                    fecha_lanzamiento=txt_fecha_lanzamiento.value,
                    condicion=txt_condicion.value,
                    descripcion=txt_descripcion.value,
                    imagen=txt_imagen.value,
                    categoria_id=int(txt_categoria.value.split(":")[0]),
                    tipo_id=int(txt_tipo.value.split(":")[0])
                )
            
                bd.modificar_producto(moded)
                page.open(ft.SnackBar(ft.Text("Producto modificado"), bgcolor="green"))
            except Exception as ex:
                if txt_autor.value==None:
                    page.open(ft.SnackBar(ft.Text(f"Error: No hay un Autor Asignado"), bgcolor="red"))
                else:
                    page.open(ft.SnackBar(ft.Text(f"Error: {ex}"), bgcolor="red"))
            time.sleep(5)
            page.remove(loading)
            limpiar_campos()
            setattr(txt_codigo,"options",gen_op_codigo())
            page.update()

        def eliminar_producto(e):
            page.add(loading)
            banner = ft.Banner(
                bgcolor=ft.colors.AMBER_100,
                leading=ft.Icon(ft.icons.WARNING_AMBER_ROUNDED, color=ft.colors.AMBER, size=40),
                content=ft.Text(
                    value=f"Está seguro de que quiere eliminar el producto {prod} con clave {id}? Esta acción es permanente.",
                    color=ft.colors.BLACK,
                ),
                actions=[
                    ft.TextButton(
                        text="Eliminar", icon=ft.icons.DELETE,
                        on_click=lambda e: (bd.eliminar_producto(id),setattr(txt_codigo,"options",gen_op_codigo()),limpiar_campos(), page.close(banner))
                    ),
                    ft.TextButton(
                        text="Cancelar", icon=ft.icons.CANCEL,
                        on_click=lambda e: page.close(banner)
                    )
                ]
            )
            page.open(banner)
            page.remove(loading)
            page.update()

        def limpiar_campos():
            page.add(loading)
            txt_codigo.value = None
            txt_titulo.value = None
            txt_autor.value = ""
            txt_precio.value = ""
            txt_fecha_lanzamiento.value = ""
            txt_condicion.value = ""
            txt_descripcion.value = ""
            txt_imagen.value = ""
            txt_categoria.value = None
            txt_tipo.value = None
            imagen.src = "seleccion.png"
            datos=bd.listar_productos()
            tabla.rows=rows(datos)
            page.update()

            for campo in [txt_titulo, txt_autor, txt_precio, txt_fecha_lanzamiento,
                        txt_condicion, txt_descripcion, txt_imagen, txt_categoria,
                        txt_tipo, modificar, eliminar]:
                campo.disabled = True
            page.remove(loading)
            page.update()

        def gen_op_codigo():
            return [ft.DropdownOption(f"{prod.codigo}:{prod.titulo}",leading_icon=ft.Icons.SHOPPING_CART) for prod in bd.listar_productos()]

        txt_codigo = ft.Dropdown(
            label="Código",
            options=gen_op_codigo(),on_change=elegir_producto, expand=True, enable_search=True, enable_filter=True, editable=True,
            leading_icon=ft.Icons.CODE,
        )
        txt_titulo = ft.TextField(label="Título", disabled=True, expand=True,icon=ft.Icons.BOOK)
        
        txt_autor = ft.Dropdown(label="Autor", disabled=True, expand=True,
                                leading_icon=ft.Icons.PERSON,enable_search=True,editable=True,
                                options=[ft.DropdownOption(f"{autor.id}:{autor.autor}") for autor in bd.listar_autores()])
        
        txt_precio = ft.TextField(label="Precio", prefix_text="$", disabled=True, expand=True,icon=ft.Icons.DISCOUNT)
        txt_fecha_lanzamiento = ft.TextField(label="Fecha de Lanzamiento", on_click=calendario, disabled=True,read_only=True, expand=True,icon=ft.Icons.CALENDAR_MONTH)
        txt_condicion = ft.TextField(label="Condición", disabled=True, expand=True,icon=ft.Icons.AUTO_FIX_HIGH)
        txt_descripcion = ft.TextField(label="Descripción", disabled=True,multiline=True, expand=True,icon=ft.Icons.SHORT_TEXT)
        txt_categoria = ft.Dropdown(
            label="Categoría",
            leading_icon=ft.Icons.QUEUE_MUSIC,
            options=[ft.DropdownOption(f"{cat.id}:{cat.categoria}",leading_icon=ft.Icons.MUSIC_NOTE) for cat in bd.listar_categorias()],
            disabled=True,
            enable_search=True,
            enable_filter=True, expand=True,editable=True
        )
        txt_tipo = ft.Dropdown(
            label="Tipo",
            leading_icon=ft.Icons.ALBUM,
            options=[ft.DropdownOption(f"{tipo.id}:{tipo.tipo}",leading_icon=ft.Icons.LIBRARY_MUSIC) for tipo in bd.listar_tipos()],
            disabled=True,
            enable_search=True,
            enable_filter=True, expand=True,editable=True    
        )
        txt_imagen = ft.TextField(
            label="URL de imagen",
            disabled=True,
            on_change=lambda e: (setattr(imagen, "src", txt_imagen.value), page.update()), expand=True,icon=ft.Icons.IMAGE
        )
        imagen = ft.Image(src="seleccion.png", width=300, height=300, 
                          #fit=ft.ImageFit.CONTAIN
                          )

        modificar = ft.ElevatedButton("Modificar", icon=ft.Icons.EDIT, disabled=True, on_click=modificar_producto)
        eliminar = ft.ElevatedButton("Eliminar", icon=ft.Icons.DELETE, disabled=True, on_click=eliminar_producto)
        botones = ft.Row([modificar, eliminar], alignment=ft.MainAxisAlignment.CENTER)

        formulario = ft.Container(
            ft.Column([
                txt_codigo, txt_titulo, txt_autor, txt_precio,
                txt_fecha_lanzamiento, txt_condicion, txt_descripcion,
                txt_categoria, txt_tipo, txt_imagen, botones
                ],
                spacing=10,
                expand=True,
                scroll=ft.ScrollMode.AUTO,   
            ),
            expand=True,
        )
        seccion = ft.Container(
            content=ft.Column([
                ft.Text("Consulta de Productos",size=20,weight=ft.FontWeight.BOLD),
                ft.Row(
                [imagen, formulario],
                spacing=30,
                expand=True,
                vertical_alignment=ft.CrossAxisAlignment.START,
            ),]),
            padding=20,
            expand=True,
        )

        return seccion


    def rows(datos):
        filas = []
        for producto in datos:
            try:
                autor = bd.buscar_autor(producto.autor_id).autor
            except:
                autor = "-"
            fila = ft.DataRow([
                ft.DataCell(ft.Text(producto.codigo)),
                ft.DataCell(ft.Text(producto.titulo)),
                ft.DataCell(ft.Text(autor)),
                ft.DataCell(ft.Text(f"$ {producto.precio}")),
                ft.DataCell(ft.Text(producto.fecha_lanzamiento)),
                ft.DataCell(ft.Text(producto.condicion)),
                ft.DataCell(ft.Text(producto.descripcion)),
                ft.DataCell(ft.Text(bd.buscar_categoria(producto.categoria_id)[0])),
                ft.DataCell(ft.Text(bd.buscar_tipo(producto.tipo_id)[0])),
            ])
            filas.append(fila)
        return filas


    def generar_tabla():
        global tabla

        def filtrar(filtro):

            def on_change_categorias(e):
                datos=bd.listar_categoria(bd.obtener_categoria(categorias.value)[0])
                page.close(dialogo)
                tabla.rows=rows(datos)
                filtro_activo.value=f"Categoria: {categorias.value}"
                tabla.update()
                page.update()

            def on_change_tipos(e):
                datos=bd.listar_tipo(bd.obtener_tipo(tipos.value)[0])
                print(datos)
                page.close(dialogo)
                tabla.rows=rows(datos)
                filtro_activo.value=f"Tipo: {tipos.value}"
                tabla.update()
                page.update()

            def on_change_autores(e):
                datos=bd.listar_autor(autores.value.split(":")[0])
                print(datos)
                page.close(dialogo)
                tabla.rows=rows(datos)
                filtro_activo.value=f"Autor: {autores.value}"
                tabla.update()
                page.update()

            categorias=ft.Dropdown(label="Seleccione",options=[
                            ft.DropdownOption(cat.categoria) for cat in bd.listar_categorias()
                        ],on_change=on_change_categorias,enable_search=True,editable=True)

            tipos= ft.Dropdown(label="Seleccione",options=[
                            ft.DropdownOption(tipo.tipo) for tipo in bd.listar_tipos()
                        ],on_change=on_change_tipos,enable_search=True,editable=True)       
            
            autores=ft.Dropdown(label="Seleccione",options=[
                            ft.DropdownOption(f"{autor.id}:{autor.autor}") for autor in bd.listar_autores()
                        ],on_change=on_change_autores,enable_search=True,editable=True)
            page.add(loading)
            match filtro.lower():
                case "todos":
                    datos=bd.listar_productos()
                    filtro_activo.value=""
                    tabla.rows=rows(datos)
                    tabla.update()
                    page.update()
                case "categoria":
                    dialogo=ft.AlertDialog(
                        title=ft.Text("Categorias"),
                        content=categorias,
                        )
                    page.open(dialogo)

                case "formato":
                    dialogo=ft.AlertDialog(
                        title=ft.Text("Formatos"),
                        content=tipos
                        )
                    page.open(dialogo)
                
                case "autor":
                    dialogo=ft.AlertDialog(
                            title=ft.Text("Autores"),
                            content=autores
                            )
                    page.open(dialogo)
        
        
            page.remove(loading)
            page.update()

        datos=bd.listar_productos()
        

        columns=[ft.DataColumn(ft.Text("Código")),
             ft.DataColumn(ft.Text("Titulo")),
             ft.DataColumn(ft.Text("Autor")),
             ft.DataColumn(ft.Text("Precio")),
             ft.DataColumn(ft.Text("Fecha")),
             ft.DataColumn(ft.Text("Condición")),
             ft.DataColumn(ft.Text("Descripción")),
             ft.DataColumn(ft.Text("Categoría")),
             ft.DataColumn(ft.Text("Tipo"))
             ]

        tabla=ft.DataTable(
            columns=columns,
            rows=rows(datos)                 
        )

        filtros=ft.Dropdown(label="Filtros",
            options=[
            ft.DropdownOption("Todos"),
            ft.DropdownOption("Categoria"),
            ft.DropdownOption("Formato"),
            ft.DropdownOption("Autor")
            ],value="Todos"
            ,on_change=lambda e:filtrar(filtros.value))
        
        filtro_activo=ft.Text()
        contenedor=ft.Column([ft.Text("Tabla de Productos",size=20,weight=ft.FontWeight.BOLD),ft.Row([filtros,filtro_activo],expand=True),tabla],
                             expand=True,scroll=ft.ScrollMode.AUTO,height=1200)
        return contenedor
    
    tabs=ft.Tabs(
        tabs=[
            ft.Tab(text="Consultar", icon=ft.Icons.AMP_STORIES,content=ft.Container(content=consultas(),expand=True)),
            ft.Tab(text="Registros",icon=ft.Icons.FILTER_LIST,content=ft.Container(content=generar_tabla(),expand=True))
        ]
    )
    """
    espacio=ft.Container(
        content=ft.Column(
            [tabs],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            #expand=True
            
            
    ),
    #expand=True
    )
    return espacio"""
    
    #return ft.Container(content=tabs,expand=True)
    return tabs

def nuevo_producto(page:ft.Page):

    loading = ft.Container(
    content=ft.Column(
        [ft.ProgressRing()],
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    ),
    expand=True,
    alignment=ft.alignment.center,
)

    def calendario(e):
            page.open(
                ft.DatePicker(
                    first_date=dt.datetime(year=1900, month=10, day=1),
                    last_date=dt.datetime(year=2050, month=10, day=1),
                    on_change=lambda e: (
                        setattr(txt_fecha_lanzamiento, "value", e.control.value.strftime('%d-%m-%Y')),
                        page.update()
                    )
                )
            )

    txt_codigo = ft.TextField(label="Código",icon=ft.Icons.CODE,)
    txt_titulo = ft.TextField(label="Título",  expand=True,icon=ft.Icons.BOOK)
    txt_autor = ft.Dropdown(label="Autor", expand=True,
                                leading_icon=ft.Icons.PERSON,enable_search=True,editable=True,
                                options=[ft.DropdownOption(f"{autor.id}:{autor.autor}") for autor in bd.listar_autores()])
        
    txt_precio = ft.TextField(label="Precio", prefix_text="$", expand=True,icon=ft.Icons.DISCOUNT)
    txt_fecha_lanzamiento = ft.TextField(label="Fecha de Lanzamiento", on_click=calendario,read_only=True, expand=True,icon=ft.Icons.CALENDAR_MONTH)
    txt_condicion = ft.TextField(label="Condición", expand=True,icon=ft.Icons.AUTO_FIX_HIGH)
    txt_descripcion = ft.TextField(label="Descripción", multiline=True, expand=True,icon=ft.Icons.SHORT_TEXT)
    txt_categoria = ft.Dropdown(
        label="Categoría",
        leading_icon=ft.Icons.QUEUE_MUSIC,
        options=[ft.DropdownOption(f"{cat.id}:{cat.categoria}",leading_icon=ft.Icons.MUSIC_NOTE) for cat in bd.listar_categorias()],
        enable_search=True,
        enable_filter=True, expand=True,editable=True
    )
    txt_tipo = ft.Dropdown(
        label="Tipo",
        leading_icon=ft.Icons.ALBUM,
        options=[ft.DropdownOption(f"{tipo.id}:{tipo.tipo}",leading_icon=ft.Icons.LIBRARY_MUSIC) for tipo in bd.listar_tipos()],
        enable_search=True,
        enable_filter=True, expand=True,editable=True    
    )
    txt_imagen = ft.TextField(
        label="URL de imagen",
        on_change=lambda e: (setattr(imagen, "src", txt_imagen.value), page.update()), expand=True,icon=ft.Icons.IMAGE
    )
    imagen = ft.Image(src="seleccion.png", width=250, height=250, fit=ft.ImageFit.CONTAIN)

    def agregar_producto(e):
        try:
            page.add(loading)
            autor_id=bd.existe_autor(txt_autor.value.split(":")[1].lower(),True)
            prod=Producto(
                codigo=txt_codigo.value,
                titulo=txt_titulo.value,
                autor_id=autor_id,
                precio=float(txt_precio.value),
                fecha_lanzamiento=txt_fecha_lanzamiento.value,
                condicion=txt_condicion.value,
                descripcion=txt_descripcion.value,
                imagen=txt_imagen.value,
                categoria_id=int(txt_categoria.value.split(":")[0]),
                tipo_id=int(txt_tipo.value.split(":")[0])
            )
            bd.agregar_producto(prod)
            page.close(dialogo)
            page.open(ft.SnackBar(ft.Text("Producto agregado a la base de datos"),bgcolor="green"))
        except Exception as ex:
            page.open(ft.SnackBar(ft.Text(f"Error: {ex}"),bgcolor="red"))
        page.remove(loading)
        page.update()

    agregar=ft.Button("agregar",icon=ft.Icons.ADD,disabled=True,on_click=agregar_producto)

    formulario =ft.Column([
            txt_codigo, txt_titulo, txt_autor, txt_precio,
            txt_fecha_lanzamiento, txt_condicion, txt_descripcion,
            txt_categoria, txt_tipo, txt_imagen,
            ],
            spacing=10,
            expand=True,
            #scroll=ft.ScrollMode.AUTO,   
    )
    """
    def verificar_campos():
        return all(
            txt.value is not None and txt.value.strip() != ""
            for txt in formulario.controls
            if isinstance(txt, ft.TextField) and txt.label != "URL de imagen"
        )
        
    for txt in formulario.controls: 
        txt.width=350
        if txt.label!="URL de imagen":
            txt.on_blur=lambda e:(setattr(txt,"error_text","Campo requerido" if txt.value is None else None),verificar_campos(),page.update())
            
    page.update()
    """

    def verificar_campos():
        campos_validos = all(
            txt.value is not None and txt.value.strip() != ""
            for txt in formulario.controls
            if txt.label != "URL de imagen"
        )
        return campos_validos

    def crear_validador(campo):
        def validar(e):
            campo.error_text = "Campo requerido" if not campo.value else None
            agregar.disabled = not verificar_campos()
            page.update()
        return validar

    for txt in formulario.controls:
        txt.width = 350
        if txt.label != "URL de imagen":
            txt.on_blur = crear_validador(txt)


    content=ft.Column(
        [imagen, formulario],
        spacing=30,
        expand=True,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        scroll=ft.ScrollMode.AUTO,
    )

    dialogo=ft.AlertDialog(
        title=ft.Text("Nuevo Producto"),
        content=content,
        actions=[agregar]
    )
    page.open(dialogo)