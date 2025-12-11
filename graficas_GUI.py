#*grafica de movimientos ventas
#*grafica de movimientos entradas
#*grafica de sucursales por sus ventas
#*grafica de productos por sus ventas
#*grafica de ventas por año

import flet as ft
import datetime as dt
import funciones_bd as bd
import clases as cl
import random

def interfaz_graficas(page:ft.Page):

    def calcular_venta(producto:cl.Producto,cantidad:int):
        return producto.precio*cantidad

    def filtrar_datos():
            dia1,mes1,año1=fecha_inicio.value.split()[0].split("-")
            dia2,mes2,año2=fecha_fin.value.split()[0].split("-")
            inicio,fin=dt.date(int(año1),int(mes1),int(dia1)),dt.date(int(año2),int(mes2),int(dia2))
            ventas=[]
            entradas=[]
            for reg in bd.listar_movimientos():
                #dia,mes,año=reg.fecha.split()[0].split("-")
                #fecha=dt.date(int(año),int(mes),int(dia))
                if (reg.movimiento=="salida" or reg.movimiento=="venta") and inicio<=reg.formatear_fecha().m_fecha<=fin:
                    ventas.append(reg)
                if reg.movimiento=="entrada" and inicio<=reg.formatear_fecha().m_fecha<=fin:
                    entradas.append(reg)
            return ventas,entradas

    def graf_ventas():
        """
        Gráfica que muestra las ventas desde una fecha de inicio hasta una fecha final.
        """
        colores=[ft.colors.BLUE, ft.colors.RED, ft.colors.GREEN, ft.colors.ORANGE,
        ft.colors.PURPLE, ft.colors.CYAN, ft.colors.TEAL, ft.colors.BROWN]
        datos = filtrar_datos()[0]
        change_date=ft.Button("Cambiar Fecha",ft.Icons.CALENDAR_VIEW_MONTH,on_click=lambda e:page.open(dialogo))
        download=ft.Button("Descargar",icon=ft.Icons.DOWNLOAD)
        if not datos:
            gr1.content = ft.Text("No hay datos en el rango de fechas seleccionado.")
            page.update()
            return

        barras=[]
        labels=[]
        maximo=max([calcular_venta(bd.buscar_producto(reg.producto), reg.stock) for reg in datos])

        for i, reg in enumerate(datos):
            producto = bd.buscar_producto(reg.producto)
            venta_total = calcular_venta(producto, reg.stock)

            barras.append(ft.BarChartGroup(
                x=i,
                bar_rods=[
                    ft.BarChartRod(
                        from_y=0,
                        to_y=venta_total,
                        color=random.choice(colores),
                        width=40,
                        tooltip=f"{reg.sucursal}\n{producto.codigo}\n${venta_total}",
                        border_radius=0,
                    )
                ]
            ))

            labels.append(
                ft.ChartAxisLabel(
                    value=i,
                    label=ft.Text(f"Suc. {reg.sucursal}")
                )
            )
            

        grafica = ft.BarChart(
            bar_groups=barras,
            border=ft.border.all(1, ft.Colors.GREY_400),
            top_axis=ft.ChartAxis(
                title=ft.Text(f"Gráfica de Ventas desde {fecha_inicio.value} hasta {fecha_fin.value}",
                            weight=ft.FontWeight.BOLD, size=20),
                title_size=40,labels=[ft.ChartAxisLabel(value=i,label=ft.Text(i+1)) for i in range(len(datos))]
            ),
            bottom_axis=ft.ChartAxis(title=ft.Text("Sucursales (Id)"),labels=labels, labels_size=20),
            left_axis=ft.ChartAxis(
                labels_size=40,
                title=ft.Text("Ventas ($)", weight=ft.FontWeight.BOLD),
                title_size=40
            ),
            horizontal_grid_lines=ft.ChartGridLines(),
            expand=True,
            interactive=True,
            max_y=maximo * 1.3
        )

        
        gr1.content =ft.Container(content=ft.Column([grafica,ft.Row([change_date,download])],expand=True,
                                                    #scroll=ft.ScrollMode.AUTO
                                                    ),expand=True)
        #gr1.content=grafica
        page.update()

    def graf_entradas():#2
        """
        gráfica que muestra las entradas desde una fecha de inicio a una fecha final
        """

        colores=[ft.colors.BLUE, ft.colors.RED, ft.colors.GREEN, ft.colors.ORANGE,
        ft.colors.PURPLE, ft.colors.CYAN, ft.colors.TEAL, ft.colors.BROWN]
        datos = filtrar_datos()[1]
        change_date=ft.Button("Cambiar Fecha",ft.Icons.CALENDAR_VIEW_MONTH,on_click=lambda e:page.open(dialogo))
        download=ft.Button("Descargar",icon=ft.Icons.DOWNLOAD)
        if not datos:
            gr1.content = ft.Text("No hay datos en el rango de fechas seleccionado.")
            page.update()
            return

        barras=[]
        labels=[]
        maximo=max([calcular_venta(bd.buscar_producto(reg.producto), reg.stock) for reg in datos])

        for i, reg in enumerate(datos):
            producto = bd.buscar_producto(reg.producto)
            venta_total = calcular_venta(producto, reg.stock)

            barras.append(ft.BarChartGroup(
                x=i,
                bar_rods=[
                    ft.BarChartRod(
                        from_y=0,
                        to_y=venta_total,
                        color=random.choice(colores),
                        width=40,
                        tooltip=f"{reg.sucursal}\n{producto.codigo}\n${venta_total}",
                        border_radius=0,
                    )
                ]
            ))

            labels.append(
                ft.ChartAxisLabel(
                    value=i,
                    label=ft.Text(f"Suc. {reg.sucursal}")
                )
            )
            

        grafica = ft.BarChart(
            bar_groups=barras,
            border=ft.border.all(1, ft.Colors.GREY_400),
            top_axis=ft.ChartAxis(
                title=ft.Text(f"Gráfica de Entradas desde {fecha_inicio.value} hasta {fecha_fin.value}",
                            weight=ft.FontWeight.BOLD, size=20),
                title_size=40,labels=[ft.ChartAxisLabel(value=i,label=ft.Text(i+1)) for i in range(len(datos))]
            ),
            bottom_axis=ft.ChartAxis(title=ft.Text("Sucursales (Id)"),labels=labels, labels_size=20),
            left_axis=ft.ChartAxis(
                labels_size=40,
                title=ft.Text("Ventas ($)", weight=ft.FontWeight.BOLD),
                title_size=40
            ),
            horizontal_grid_lines=ft.ChartGridLines(),
            expand=True,
            interactive=True,
            max_y=maximo * 1.3
        )

        gr2.content =ft.Container(content=
        ft.Column([grafica,ft.Row([change_date,download])],expand=True,
                  #scroll=ft.ScrollMode.AUTO
                  ),
                  expand=True)
        #gr2.content=grafica
        page.update()

    def graf_sucs_ventas():#3
        """
        grafica de todas las sucursales por sus ventas desde una fecha de inicio a una fecha final
        """
        def on_chart_event(e: ft.PieChartEvent):
            for idx, section in enumerate(pastel.sections):
                section.border_side = (
                    hovered_border if idx == e.section_index else normal_border
                )
            pastel.update()
            page.update()


        def filtrar_datos():
            dia1,mes1,año1=fecha_inicio.value.split()[0].split("-")
            dia2,mes2,año2=fecha_fin.value.split()[0].split("-")
            inicio,fin=dt.date(int(año1),int(mes1),int(dia1)),dt.date(int(año2),int(mes2),int(dia2))
            datos={suc.id:0 for suc in bd.listar_sucursales()}
            for reg in bd.listar_movimientos():
                #dia,mes,año=reg.fecha.split()[0].split("-")
                #fecha=dt.date(int(año),int(mes),int(dia))
                if (reg.movimiento=="salida" or reg.movimiento=="venta") and inicio<=reg.formatear_fecha().m_fecha<=fin:
                    producto=bd.buscar_producto(reg.producto)
                    datos[reg.sucursal]+=calcular_venta(producto,reg.stock)
            return datos
        
        normal_border = ft.BorderSide(0, ft.colors.with_opacity(0, ft.colors.WHITE))
        hovered_border = ft.BorderSide(6, ft.colors.WHITE)

        colores=[ft.colors.BLUE, ft.colors.RED, ft.colors.GREEN, ft.colors.ORANGE,
        ft.colors.PURPLE, ft.colors.CYAN, ft.colors.TEAL, ft.colors.BROWN]
        datos = filtrar_datos()
        total=sum(datos.values())
        rebanadas=[]
        try:
            for id,ventas in datos.items():
                suc=bd.buscar_sucursal(id)
                rebanadas.append(
                    ft.PieChartSection(
                        value=ventas/total*100,
                        title=f"Suc. {suc.id}:{ventas}",
                        color=random.choice(colores),
                        radius=220 if ventas==max(datos.values()) else 200,
                        border_side=normal_border,
                    )
                )

            pastel=ft.PieChart(
                sections=rebanadas,
                center_space_radius=0,
                on_chart_event=on_chart_event,
                sections_space=2
            )
        except:
            pastel=ft.Text("No hay Datos para graficar")
        grafica=ft.Container(content=pastel)
        #gr3.content=pastel
        change_date=ft.Button("Cambiar Fecha",ft.Icons.CALENDAR_VIEW_MONTH,on_click=lambda e:page.open(dialogo))
        download=ft.Button("Descargar",icon=ft.Icons.DOWNLOAD)
        gr3.content =ft.Container(content=ft.Column([ft.Text(f"Gráfica de Entradas desde {fecha_inicio.value} hasta {fecha_fin.value}",
                            weight=ft.FontWeight.BOLD, size=20),grafica,
                            ft.Row([change_date,download])],expand=True,spacing=70,scroll=ft.ScrollMode.AUTO),expand=True,padding=20)
        page.update()

    def graf_prod_ventas():#4
        datos = filtrar_datos()[0]
        prods = {}

        for d in datos:
            if d.producto not in prods:
                prods[d.producto] = 0
            prods[d.producto] += calcular_venta(bd.buscar_producto(d.producto), d.stock)

        top10 = sorted(prods.items(), key=lambda x: x[1], reverse=True)

        barras = []
        labels = []
        colores = [ft.colors.BLUE, ft.colors.RED, ft.colors.GREEN, ft.colors.ORANGE,
                ft.colors.PURPLE, ft.colors.CYAN, ft.colors.TEAL, ft.colors.BROWN]


        for i, (prod_id, venta_total) in enumerate(top10):
            producto = bd.buscar_producto(prod_id)
            barras.append(ft.BarChartGroup(
                x=i,
                bar_rods=[
                    ft.BarChartRod(
                        from_y=0,
                        to_y=venta_total,
                        color=random.choice(colores),
                        width=40,
                        tooltip=f"{producto.titulo}\n${venta_total}",
                        border_radius=0,
                    )
                ]
            ))

            labels.append(
                ft.ChartAxisLabel(
                    value=i,
                    label=ft.Text(producto.codigo)
                )
            )


        grafica = ft.BarChart(
            bar_groups=barras,
            border=ft.border.all(1, ft.Colors.GREY_400),
            top_axis=ft.ChartAxis(
                title=ft.Text(f"Gráfica de productos más vendidos desde {fecha_inicio.value} hasta {fecha_fin.value}",
                            weight=ft.FontWeight.BOLD, size=20),
                title_size=40,
                labels=[] 
            ),
            bottom_axis=ft.ChartAxis(title=ft.Text("Productos (código)"), labels=labels, labels_size=20),
            left_axis=ft.ChartAxis(
                labels_size=40,
                title=ft.Text("Ventas ($)", weight=ft.FontWeight.BOLD),
                title_size=40
            ),
            horizontal_grid_lines=ft.ChartGridLines(),
            expand=True,
            interactive=True,
        )

        change_date = ft.ElevatedButton("Cambiar Fecha", icon=ft.icons.CALENDAR_MONTH, on_click=lambda e: page.open(dialogo))
        download = ft.ElevatedButton("Descargar", icon=ft.icons.DOWNLOAD)

        gr4.content = ft.Container(
            content=ft.Column([grafica, ft.Row([change_date, download])], expand=True),
            expand=True
        )
        page.update()

        
        

        
        

    def graf_ventas_año():#5
        """
        gráfica de ventas por años, año de inicio, año de fin
        """
        '''
        def filtrar_datos():
            datos={}
            for reg in bd.listar_movimientos():
                dia,mes,año=reg.fecha.split()[0].split("-")
                #fecha=dt.date(int(año),int(mes),int(dia))
                if año not in datos.keys():
                    datos[año]=0
                if (reg.movimiento=="salida" or reg.movimiento=="venta"):
                    venta= calcular_venta(bd.buscar_producto(reg.producto), reg.stock)
                    datos[año]+=venta
            return datos
        
        def graf():
            dots=[]
            labels_bottom=[]
            
            for i,(key,venta) in enumerate(sorted(datos.items())):
                dots.append(ft.LineChartDataPoint(i,venta))
                labels_bottom.append(ft.ChartAxisLabel(i,ft.Text(key)))
            labels_side=[ft.ChartAxisLabel(l,ft.Text(f"${max(datos.values())*l}")) for l in range(11) ]
            return dots,labels_bottom,labels_side

        datos=filtrar_datos()
        lineas=ft.LineChart(
            data_series=[ft.LineChartData(graf()[0],stroke_width=8,color=ft.Colors.LIGHT_GREEN)],
            border=ft.border.all(1, ft.Colors.BLACK),
            bottom_axis=ft.ChartAxis(ft.Text("Años"),labels=graf()[1]),
            left_axis=ft.ChartAxis(ft.Text("Ventas"),labels=graf()[2])
        )
        #change_date=ft.Button("Cambiar Fecha",ft.Icons.CALENDAR_VIEW_MONTH,on_click=lambda e:page.open(dialogo))
        download=ft.Button("Descargar",icon=ft.Icons.DOWNLOAD)
        gr5.content =ft.Container(content=lineas,expand=True)
                                  #ft.Column([lineas],expand=True,
                                                    #scroll=ft.ScrollMode.AUTO
                                   #                 ),expand=True)
        #gr1.content=grafica
        page.update()'''
        
        def filtrar_datos():
            datos_ventas = {}
            datos_entradas={}
            for reg in bd.listar_movimientos():
                dia, mes, año = reg.fecha.split()[0].split("-")
                if año not in datos_entradas:
                    datos_ventas[año] = 0
                    datos_entradas[año]=0
                if reg.movimiento in ["salida", "venta"]:
                    venta = calcular_venta(bd.buscar_producto(reg.producto), reg.stock)
                    datos_ventas[año] += venta
                if reg.movimiento=="entrada":
                    venta = calcular_venta(bd.buscar_producto(reg.producto), reg.stock)
                    datos_entradas[año] += venta
            return datos_entradas,datos_ventas

        def graf():
            entradas = []
            salidas =[]
            labels_bottom = []
            max_venta = max(datos_salidas.values())
            max_entrada = max(datos_entradas.values())
            maximo=max([max_venta,max_entrada])
            for i, (key, venta) in enumerate(sorted(datos_salidas.items())):
                salidas.append(ft.LineChartDataPoint(i, venta))
                labels_bottom.append(ft.ChartAxisLabel(i, ft.Text(key)))
            for i, (key, entrada) in enumerate(sorted(datos_entradas.items())):
                entradas.append(ft.LineChartDataPoint(i, entrada))
            
            labels_side = [
                ft.ChartAxisLabel(round(maximo * l / 10),
                    ft.Text(f"${round((maximo * l / 10)/1000)}k", size=14, weight=ft.FontWeight.BOLD)
                ) for l in range(11)]

            return salidas,entradas, labels_bottom, labels_side


        # Obtener los datos
        datos_entradas, datos_salidas = filtrar_datos()

        # Generar los puntos y etiquetas una sola vez
        salidas, entradas, labels_bottom, labels_side = graf()

        lineas = ft.LineChart(
            data_series=[
                ft.LineChartData(salidas, stroke_width=8, color=ft.Colors.LIGHT_GREEN),
                ft.LineChartData(entradas, stroke_width=8, color=ft.Colors.RED)
            ],
            border=ft.border.all(1, ft.Colors.BLACK),
            bottom_axis=ft.ChartAxis(title=ft.Text("Años"), labels=labels_bottom,labels_size=40,),
            left_axis=ft.ChartAxis(title=ft.Text("Ventas"), labels=labels_side,labels_size=40,),

            expand=True,
            min_y=0,
            horizontal_grid_lines=ft.ChartGridLines(),
        )
        download=ft.Button("Descargar",icon=ft.Icons.DOWNLOAD)
        # Mostrar la gráfica con padding para que no se corte
        grafica=ft.Container(
            content=lineas,
            padding=20,        # Espacio interno para mostrar ejes completos
            margin=10,         # Espacio externo por si está muy pegado al borde
            height=500,        # Puedes ajustar según necesidad
            width=900,         # Suficiente para muchos años
            expand=True,
        )
        gr5.content =ft.Container(content=
                                  ft.Column([
                                      ft.Row([ft.Text("Gráfica de",weight=ft.FontWeight.BOLD,size=20),
                                              ft.Text("Entradas",color=ft.Colors.RED,weight=ft.FontWeight.BOLD,size=20),
                                              ft.Text("Ventas",color=ft.Colors.LIGHT_GREEN,weight=ft.FontWeight.BOLD,size=20),]),
                                      grafica,download,
                                      ],expand=True,),expand=True)

        page.update()



    def confirmar(e):
        graf_ventas()
        graf_entradas()
        graf_sucs_ventas()
        graf_prod_ventas()
        graf_ventas_año()
        page.close(dialogo)
        
    def verificar(e):
        if fecha_inicio.value!="" and fecha_fin!="":
            confirm.disabled=False
        page.update()

    def calendario(e,campo):
            try:
                dia, mes, año = campo.value.split("-")
                fecha=dt.date(int(año), int(mes), int(dia))
            except:
                fecha=None
            page.open(
                ft.DatePicker(
                    value= fecha if fecha is not None else None ,
                    first_date=dt.datetime(year=1900, month=10, day=1),
                    last_date=dt.datetime(year=2050, month=10, day=1),
                    on_change=lambda e: (
                        setattr(campo, "value", e.control.value.strftime('%d-%m-%Y')),
                        page.update()
                    )
                )
            )

    fecha_inicio=ft.TextField(label="Fecha de Inicio",read_only=True,
                             on_blur=verificar)
    fecha_inicio.on_click=lambda e,campo=fecha_inicio:calendario(e,campo)
    fecha_fin=ft.TextField(label="Fecha de Fin",read_only=True,
                             on_blur=verificar)
    fecha_fin.on_click=lambda e,campo=fecha_fin:calendario(e,campo)
    confirm=ft.Button("Confirmar",on_click=confirmar,disabled=True)
    dialogo=ft.AlertDialog(title=ft.Text("Seleccione"),
                           content=ft.Column([fecha_inicio,fecha_fin],tight=True),
                           actions=[confirm])
    

    gr1=ft.Tab("Movimientos Ventas",content=ft.Text("No hay Contenido Por Mostrar",weight=ft.FontWeight.BOLD,size=20))
    gr2=ft.Tab("Movimientos Entradas",content=ft.Text("No hay Contenido Por Mostrar",weight=ft.FontWeight.BOLD,size=20))
    gr3=ft.Tab("Ventas Por Sucursales",content=ft.Text("No hay Contenido Por Mostrar",weight=ft.FontWeight.BOLD,size=20))
    gr4=ft.Tab("Ventas de Productos",content=ft.Text("No hay Contenido Por Mostrar",weight=ft.FontWeight.BOLD,size=20))
    gr5=ft.Tab("Ventas por Años",content=ft.Text("No hay Contenido Por Mostrar",weight=ft.FontWeight.BOLD,size=20))
    tabs=ft.Tabs(
        tabs=[gr1,gr2,gr3,gr4,gr5]         
    )
    page.open(dialogo)
    return tabs
    
