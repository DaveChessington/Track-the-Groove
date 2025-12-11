import flet as ft 
from clases import Sucursal
import funciones_bd as bd
 
def interfaz_sucursales(e,page:ft.Page,fun):

    def control(e,fun):
        match fun:
            case "nueva":
                nueva_sucursal(e)
            case "modificar":
                modificar_sucursal(e)
            case "eliminar":
                eliminar_sucursal(e)

    def nueva_sucursal(e):
        def guardar(e):
            if nombre.value and numero.value and direccion.value:
                sucursal=Sucursal(nombre.value,numero.value,direccion.value)
                sucursales=bd.listar_sucursales()
                if sucursal.nombre not in [suc.nombre for suc in sucursales]: 
                    bd.agregar_sucursal(sucursal)
                    page.open(ft.SnackBar(ft.Text("Sucursal registrada exitosamente"),bgcolor="green"))
                    page.close(ventana)
                else:
                    page.open(ft.SnackBar(ft.Text("Nombre de sucursal ya registrado"),bgcolor="red"))
            else:
                page.open(ft.SnackBar(ft.Text("Ingrese todos los campos"),bgcolor="red"))
        nombre=ft.TextField(label="Nombre",autofocus=True,on_blur=lambda e:(setattr(nombre,"error_text","" if nombre.value else "Campo requerido"),nombre.update()))
        numero=ft.TextField(label="Número",autofocus=True,on_blur=lambda e:(setattr(numero,"error_text","" if numero.value else "Campo requerido"),numero.update()))
        direccion=ft.TextField(label="Dirección",autofocus=True,icon=ft.Icons.ADD_LOCATION,on_blur=lambda e:(setattr(direccion,"error_text","" if nombre.value else "Campo requerido"),direccion.update()))
        ventana=ft.AlertDialog(
            title=ft.Text("Nueva sucursal"),
            content=ft.Column([
                nombre,numero,direccion
            ],tight=True),
            actions=[ft.Button("Guardar",on_click=guardar,icon=ft.Icons.SAVE,tooltip="Guardar")],
        )
        page.open(ventana)
    

    def modificar_sucursal(e):
        sucursal=None
        def mod(e): 
            nonlocal sucursal
            sucursal.nombre=nombre.value if nombre.value else None
            sucursal.direccion=direccion.value if direccion.value else None
            sucursal.numero=numero.value if numero.value else None
            try:
                bd.modificar_sucursal(sucursal)
                page.open(ft.SnackBar(ft.Text("Sucursal modificada exitosamente"),bgcolor="green"))
                page.close(dialogo)
                
            except Exception as x:
                page.open(ft.SnackBar(ft.Text(f"Error al modificar sucursal: {x}"),bgcolor="red"))
            page.update()

        com_mod=ft.Column([nombre:=ft.TextField(label="Nombre"),
            direccion:=ft.TextField(label="Dirección"),
            numero:=ft.TextField(label="Numero"),
            modificar:=ft.Button("Modificar",on_click=mod,icon=ft.Icons.EDIT)],tight=True,alignment=ft.MainAxisAlignment.CENTER)
        

        def seleccionada(e):
            nonlocal sucursal
            setattr(dialogo,"content",com_mod)
            dialogo.title=ft.Text("Modificar Sucursal")
            id_sucursal=int(sucs.value.split(":")[0])
            sucursal=bd.buscar_sucursal(id_sucursal)
            nombre.value=sucursal.nombre
            direccion.value=sucursal.direccion
            numero.value=sucursal.numero
            page.update()

        sucs=ft.Dropdown(
            label="Sucursales",
            options=[ft.DropdownOption(f"{suc.id}:{suc.nombre}",leading_icon=ft.Icons.BUSINESS) 
                     for suc in bd.listar_sucursales()],
            on_change=seleccionada,
            expand=True,width=250,leading_icon=ft.Icons.SEARCH,enable_filter=True,enable_search=True,editable=True,
        )

        dialogo=ft.AlertDialog(
            title=ft.Text("Buscar Sucursal"),
            content=ft.Column([sucs],expand=True,tight=True),

        )
        page.open(dialogo)

    def eliminar_sucursal(e):
        sucursal=None

        def eliminar(e):
            nonlocal sucursal
            bd.eliminar_sucursal(sucursal.id)
            page.open(ft.SnackBar(ft.Text("Sucursal eliminada exitosamente"),bgcolor="green"))
            page.close(dialogo)
            page.update()

        def seleccionada(e):
            nonlocal sucursal
            dialogo.title=ft.Text("Eliminar Sucursal")
            id_sucursal=int(sucs.value.split(":")[0])
            sucursal=bd.buscar_sucursal(id_sucursal)
            dialogo.content=ft.Row([ft.Icon(ft.Icons.ERROR_OUTLINE,size=45),ft.Text(f"¿Desea eliminar la sucursal {sucursal.nombre}?",size=20,weight=ft.FontWeight.BOLD)])
            dialogo.actions=[ft.Button("Eliminar",on_click=eliminar,
                                       icon=ft.Icons.DELETE,tooltip="Eliminar")]
            page.update()

        sucs=ft.Dropdown(
            label="Sucursales",
            options=[ft.DropdownOption(f"{suc.id}:{suc.nombre}",leading_icon=ft.Icons.BUSINESS) 
                     for suc in bd.listar_sucursales()],
            on_change=seleccionada,
            expand=True,width=250,leading_icon=ft.Icons.SEARCH,enable_filter=True,enable_search=True,editable=True,
        )

        dialogo=ft.AlertDialog(
            title=ft.Text("Buscar Sucursal"),
            content=ft.Column([sucs],expand=True,tight=True),

        )
        page.open(dialogo)
    control(e,fun)
