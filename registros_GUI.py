import flet as ft
import clases as cl
import datetime
import time
import funciones_bd as bd

def interfaz_registros(page:ft.Page):

    loading = ft.Container(
    content=ft.Column(
        [ft.ProgressRing()],
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    ),
    expand=True,
    alignment=ft.alignment.center,
)

    def nuevo_movimiento():
        canvas=ft.Container(expand=True)
        def calendar(e):
            cal=ft.DatePicker(
                on_change=lambda e:(setattr(fecha,"value",f"{e.control.value.strftime('%d-%m-%Y')}"),page.update())
            
            )
            page.open(cal) 

        def clock(e):
            tim=ft.TimePicker(on_change=lambda e:(setattr(hora,"value",f"{e.control.value}"),page.update()))    
            page.open(tim)
        
        def verificar():
            guardar_btn.disabled = not all([productos.value, sucursales.value, fecha.value, movimiento.value, cont.value])
            page.update()
        
        def guardar(e):
            try:
                id_prod=productos.value.split(":")[0]
                id_suc=int(sucursales.value.split(":")[0])
                fecha_reg=f"{fecha.value} {hora.value}"
                mov=movimiento.value
                n_stock=int(cont.value)
                page.add(loading)
                bd.registrar_productos(cl.Registro(id_prod,id_suc,mov,fecha_reg,n_stock))   
                page.open(ft.SnackBar(ft.Text("Movimiento de Prodcuto registrado"),bgcolor="green"))
                crear_tabla("todos")
                limpiar_campos()
            except Exception as ex:
                page.open(ft.SnackBar(ft.Text(f"Error al registrar movimiento: {ex}"),bgcolor="red"))
            page.remove(loading)
            page.update()

        def limpiar_campos():
            productos.value=None
            sucursales.value=None
            fecha.value=None
            hora.value=None
            movimiento.value=None
            cont.value=None
            page.update()
            

        imagen=ft.Image(src="seleccion.png",width=300,height=300)
        productos=ft.Dropdown(
            options=[ft.DropdownOption(f"{prod.codigo}:{prod.titulo}",leading_icon=ft.Icons.MUSIC_NOTE) for prod in bd.listar_productos()],width=300,
            on_change=lambda e:(setattr(imagen,"src",bd.buscar_producto(productos.value.split(":")[0]).imagen),page.update()),enable_filter=True,enable_search=True,editable=True, label="Producto",leading_icon=ft.Icons.ALBUM,
            on_blur=lambda e:(setattr(productos,"error_text","Campo Requerido" if not productos.value else None),verificar()))
        sucursales=ft.Dropdown(
            options=[ft.DropdownOption(f"{suc.id}:{suc.nombre}",leading_icon=ft.Icons.STORE) for suc in bd.listar_sucursales()],
            on_blur=lambda e:(setattr(sucursales,"error_text","Campo Requerido" if not sucursales.value else None),verificar()),
            enable_filter=True,enable_search=True,editable=True,label="Sucursales", leading_icon=ft.Icons.BUSINESS,width=300)
        fecha=ft.TextField(label="Fecha",icon=ft.Icons.CALENDAR_MONTH,read_only=True,on_click=calendar,
                            on_blur=lambda e:(setattr(fecha,"error_text","Campo Requerido" if not fecha.value else None),verificar()))
        hora=ft.TextField(label="Hora (Opcional)",read_only=True,icon=ft.Icons.ACCESS_TIME,on_click=clock)
        movimiento=ft.RadioGroup(
            content=ft.Column([
                ft.Text("Tipo de Movimiento",size=15,weight=ft.FontWeight.BOLD),
                ft.Radio(label="Entrada",value="entrada"),
                ft.Radio(label="Venta",value="venta")
            ])
        )

        cont=ft.TextField(
            value="0",
            label="Stock",
            keyboard_type=ft.KeyboardType.NUMBER,
            on_blur=lambda e: (
                setattr(cont, "error_text", "Solo Números" if not cont.value.isnumeric() else None),verificar()
            )
        )
        stock = ft.Row([
            ft.IconButton(
                icon=ft.Icons.EXPOSURE_PLUS_1,
                on_click=lambda e: (
                    setattr(cont, "value", str(int(cont.value) + 1)),
                    page.update()
                )
            ),
            cont,
            ft.IconButton(
                icon=ft.Icons.EXPOSURE_MINUS_1,
                on_click=lambda e: (
                    setattr(cont, "value", str(int(cont.value) - 1) if cont.value.isnumeric() and int(cont.value) > 0 else cont.value),
                    page.update()
                )
            )
        ])
        guardar_btn=ft.Button("Guardar",icon=ft.Icons.SAVE,disabled=True, on_click=guardar)
        canvas.content= ft.Column([
            ft.Text("Nuevo Movimiento", size=20, weight=ft.FontWeight.BOLD),
            ft.Row([
                imagen,
                ft.Column([
                    ft.Row([
                    ft.Column([productos, sucursales],spacing=25),
                    ft.Column([fecha, hora],spacing=25),
                    ],spacing=100),
                    ft.Column([movimiento,stock,guardar_btn],spacing=25)
                ],spacing=25,scroll=ft.ScrollMode.AUTO)
            ],spacing=50),
        ],expand=True,spacing=25)
        return canvas

    def crear_tabla(mov):
        try:
            """columnas=[ft.DataColumn(ft.Text("id")),ft.DataColumn(ft.Text("Producto")),ft.DataColumn(ft.Text("Sucursal")),ft.DataColumn(ft.Text("Tipo de Movimiento")),ft.DataColumn(ft.Text("Stock"))]"""
            filas=[]
            match mov.lower():
                case "fechas":
                    def op_seleccionada(e):
                        dia_inicio,mes_inicio,año_inicio=fecha_inicio.value.split("-")
                        dia_fin,mes_fin,año_fin=fecha_fin.value.split("-")
                        inicio=datetime.date(int(año_inicio),int(mes_inicio),int(dia_inicio))
                        fin=datetime.date(int(año_fin),int(mes_fin),int(dia_fin))
                        filter_op.value=filter_op.value=f"Fecha de Inicio: {inicio.strftime('%d-%m-%Y')}\nFecha de Fin: {fin.strftime('%d-%m-%Y')}"
                        if inicio>fin:
                            page.open(ft.SnackBar(ft.Text("La fecha inicial no puede ser después de la fecha final")))
                            return 
                        else:
                            columnas=[ft.DataColumn(ft.Text(i)) for i in bd.listar_movimientos()[0].__dict__.keys()]
                            registros=[r.formatear_fecha() for r in bd.listar_movimientos()]
                            for reg in [r for r in registros if inicio<=r.m_fecha<=fin]:
                                cells=[]
                                for key,value in reg.__dict__.items():
                                    if key.lower()=="producto":
                                        cells.append(ft.DataCell(ft.Text(f"{value}:{bd.buscar_producto(value).titulo}")))
                                    elif key.lower()=="sucursal":
                                        cells.append(ft.DataCell(ft.Text(f"{value}:{bd.buscar_sucursal(value).nombre}")))
                                    elif key.lower()=="movimiento":
                                        cells.append(ft.DataCell(ft.Text(f"{value}",color="green" if value=="entrada" else "orange")))
                                    else:
                                        if key!="m_fecha" and key!="tiempo":
                                            cells.append(ft.DataCell(ft.Text(f"{value}"))) 
                                filas.append(ft.DataRow(cells))

                            tabla.columns=columnas
                            tabla.rows=filas
                            page.close(dialogo)
                        page.update()

                    def calendario(e,fecha):
                        page.open(ft.DatePicker(
                            on_change=lambda e:(setattr(fecha,"value",f"{e.control.value.strftime('%d-%m-%Y')}"),page.update())
                        ))
                    fecha_inicio=ft.TextField(label="Fecha inicial",on_click=lambda e:calendario(e,fecha_inicio),read_only=True)
                    fecha_fin=ft.TextField(label="Fecha Final",on_click=lambda e:calendario(e,fecha_fin),read_only=True)
                    dialogo=ft.AlertDialog(
                        title=ft.Text("Fecha"),
                        content=ft.Column([fecha_inicio,fecha_fin],expand=True,tight=True),
                        actions=[ft.Button("Filtrar",on_click=op_seleccionada)]
                    )
                    page.open(dialogo)

                case "entradas":
                    filter_op.value=""
                    for reg in bd.listar_movimientos():
                        cells=[]
                        if reg.movimiento=="entrada":
                            for key,value in reg.__dict__.items():
                                if key.lower()=="producto":
                                    cells.append(ft.DataCell(ft.Text(f"{value}:{bd.buscar_producto(value).titulo}")))
                                elif key.lower()=="sucursal":
                                    cells.append(ft.DataCell(ft.Text(f"{value}:{bd.buscar_sucursal(value).nombre}")))
                                elif key.lower()=="movimiento":
                                    cells.append(ft.DataCell(ft.Text(f"{value}",color="green")))
                                else:
                                    cells.append(ft.DataCell(ft.Text(f"{value}"))) 
                            filas.append(ft.DataRow(cells))
                    tabla.rows=filas
                    page.update()
                
                case "ventas":
                    filter_op.value=""
                    for reg in bd.listar_movimientos():
                        cells=[]
                        if reg.movimiento=="venta" or reg.movimiento=="salida":
                            for key,value in reg.__dict__.items():
                                if key.lower()=="producto":
                                    cells.append(ft.DataCell(ft.Text(f"{value}:{bd.buscar_producto(value).titulo}")))
                                elif key.lower()=="sucursal":
                                    cells.append(ft.DataCell(ft.Text(f"{value}:{bd.buscar_sucursal(value).nombre}")))
                                elif key.lower()=="movimiento":
                                    cells.append(ft.DataCell(ft.Text(f"{value}",color="orange")))
                                else:
                                    cells.append(ft.DataCell(ft.Text(f"{value}"))) 
                            filas.append(ft.DataRow(cells))
                    tabla.rows=filas
                    page.update()

                case "sucursal":
                    def op_seleccionada(e):
                        id,suc=op.value.split(":")
                        filter_op.value=f"Sucursal seleccionada {id},{suc}"
                        columnas=[ft.DataColumn(ft.Text(i)) for i in bd.listar_movimientos()[0].__dict__.keys()]
                        for reg in [r for r in bd.listar_movimientos() if r.sucursal==int(id)]:
                            cells=[]
                            for key,value in reg.__dict__.items():
                                if key.lower()=="producto":
                                    cells.append(ft.DataCell(ft.Text(f"{value}:{bd.buscar_producto(value).titulo}")))
                                elif key.lower()=="sucursal":
                                    cells.append(ft.DataCell(ft.Text(f"{value}:{bd.buscar_sucursal(value).nombre}")))
                                elif key.lower()=="movimiento":
                                    cells.append(ft.DataCell(ft.Text(f"{value}",color="green" if value=="entrada" else "orange")))
                                else:
                                    cells.append(ft.DataCell(ft.Text(f"{value}"))) 
                            filas.append(ft.DataRow(cells))

                        tabla.columns=columnas
                        tabla.rows=filas
                        page.close(dialogo)
                        page.update()

                    op=ft.Dropdown(options=[ft.DropdownOption(f"{suc.id}:{suc.nombre}") for suc in bd.listar_sucursales()],on_change=op_seleccionada)
                    dialogo=ft.AlertDialog(
                        title=ft.Text("Seleccione una sucursal"),
                        content=op
                    )
                    page.open(dialogo)
                
                case "producto":
                    def op_seleccionada(e):
                        id,prod=op.value.split(":")
                        filter_op.value=f"Producto Seleccionado {id}:{prod}"
                        columnas=[ft.DataColumn(ft.Text(i)) for i in bd.listar_movimientos()[0].__dict__.keys()]
                        for reg in [r for r in bd.listar_movimientos() if r.producto==id]:
                            cells=[]
                            for key,value in reg.__dict__.items():
                                if key.lower()=="producto":
                                    cells.append(ft.DataCell(ft.Text(f"{value}:{bd.buscar_producto(value).titulo}")))
                                elif key.lower()=="sucursal":
                                    cells.append(ft.DataCell(ft.Text(f"{value}:{bd.buscar_sucursal(value).nombre}")))
                                elif key.lower()=="movimiento":
                                    cells.append(ft.DataCell(ft.Text(f"{value}",color="green" if value=="entrada" else "orange")))
                                else:
                                    cells.append(ft.DataCell(ft.Text(f"{value}"))) 
                            filas.append(ft.DataRow(cells))

                        tabla.columns=columnas
                        tabla.rows=filas
                        page.close(dialogo)
                        page.update()
                    op=ft.Dropdown(label="Productos",options=[ft.DropdownOption(f"{prod.codigo}:{prod.titulo}") for prod in bd.listar_productos()],
                    on_change=op_seleccionada)
                    dialogo=ft.AlertDialog(
                        title=ft.Text("Seleccione un Producto"),
                        content=op
                    )
                    page.open(dialogo)

                case "todos":
                    filter_op.value=""
                    columnas=[ft.DataColumn(ft.Text(i)) for i in bd.listar_movimientos()[0].__dict__.keys()]
                    for reg in bd.listar_movimientos():
                        cells=[]
                        for key,value in reg.__dict__.items():
                            if key.lower()=="producto":
                                cells.append(ft.DataCell(ft.Text(f"{value}:{bd.buscar_producto(value).titulo}")))
                            elif key.lower()=="sucursal":
                                cells.append(ft.DataCell(ft.Text(f"{value}:{bd.buscar_sucursal(value).nombre}")))
                            elif key.lower()=="movimiento":
                                cells.append(ft.DataCell(ft.Text(f"{value}",color="green" if value=="entrada" else "orange")))
                            else:
                                cells.append(ft.DataCell(ft.Text(f"{value}"))) 
                        filas.append(ft.DataRow(cells))
                    tabla.columns=columnas
                    tabla.rows=filas
                    page.update()
        except:    
            pass

    def mostrar_movimientos():
        global tabla
        global filter_op
        filter_op=ft.Text(size=20,weight=ft.FontWeight.BOLD)
        canvas=ft.Container(expand=True)
        filtros=ft.Dropdown(label="Filtros",value="Todos",options=[
            ft.DropdownOption("Todos"),ft.DropdownOption("Entradas"),ft.DropdownOption("Ventas"),ft.DropdownOption("Producto"),ft.DropdownOption("Sucursal"),ft.DropdownOption("Fechas")
        ],on_change=lambda e:(crear_tabla(filtros.value),page.update()))

        tabla=ft.DataTable(columns=[ft.DataColumn(ft.Text("No hay Elementos por Mostrar"))])
        crear_tabla("todos")
        contenido=ft.Column(
            [
                ft.Text("Tabla de Movimientos",weight=ft.FontWeight.BOLD,),
                ft.Row([filtros,filter_op]),
                tabla
            ],scroll=ft.ScrollMode.AUTO
        )
        canvas.content=contenido
        return canvas
    
    tabs=ft.Tabs(
        tabs=[
            ft.Tab(text="Nuevo",content=nuevo_movimiento(),icon=ft.Icons.FIBER_NEW),
            ft.Tab(text="Movimientos",content=mostrar_movimientos(),icon=ft.Icons.COMPARE_ARROWS)
        ],
    )
    return tabs

#ft.app(interfaz_registros)

