import flet as ft
import clases as cl
import funciones_bd as bd

def interfaz_inventario(page:ft.Page):
    def mostrar_tabla(e):
        cont_tabla.clean()
        try:
            id=int(sucursales.value.split(":")[0])
            sucursal=bd.buscar_sucursal(id)
            columnas=[ft.DataColumn(ft.Text("id Producto")),ft.DataColumn(ft.Text("Producto")),
                    ft.DataColumn(ft.Text("Stock")),ft.DataColumn(ft.Text("Ultima Actualización"))]
            rows=[]
            for inv in bd.inventario_sucursal(id):
                
                producto=bd.buscar_producto(inv.producto)
                stock=inv.stock_total
                actualizacion=max([reg.formatear_fecha().m_fecha for reg in bd.listar_movimientos() if reg.producto==producto.codigo and reg.sucursal==id])
                
                celdas=[ft.DataCell(ft.Text(producto.codigo)),ft.DataCell(ft.Text(producto.titulo)),
                        ft.DataCell(ft.Text(stock, color= "green" if stock>0 else "red")),ft.DataCell(ft.Text(actualizacion))]
                #print(celdas)
                rows.append(ft.DataRow(celdas))

            titulo=ft.Text(f"Inventario de Sucursal: {sucursal.nombre}\nDirección: {sucursal.direccion} {sucursal.numero}\nid: {sucursal.id}",weight=ft.FontWeight.BOLD,size=20,)
            tabla=ft.DataTable(columns=columnas,rows=rows)
            cont=ft.Column([titulo,tabla],scroll=ft.ScrollMode.AUTO,expand=True)
            cont_tabla.content=cont
            page.update()
        except Exception as ex:
            page.open(ft.SnackBar(ft.Text(f"Error al generar la tabla: {ex}"),bgcolor="red"))
            print(ex)


    sucursales=ft.Dropdown(label="Sucursales",options=[ft.DropdownOption(f"{suc.id}:{suc.nombre}") for suc in bd.listar_sucursales()],
                           on_change=mostrar_tabla,
                           enable_filter=True,enable_search=True,editable=True)
    imagen=ft.Image(src="logo_bienvenida.png",height=350,width=350)
    cont_tabla=ft.Container()
    titulo=ft.Text("Consulta de Inventario",size=25,weight=ft.FontWeight.BOLD)
    return ft.Column([titulo,sucursales,ft.Row([cont_tabla,imagen],alignment=ft.MainAxisAlignment.START)],spacing=10,scroll=ft.ScrollMode.AUTO)
