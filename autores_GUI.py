import flet as ft 
from clases import Autor
import funciones_bd as bd
 
def interfaz_autores(e,page:ft.Page,fun):

    def control(e,fun):
        match fun:
            case "nueva":
                nuevo_autor(e)
            case "modificar":
                modificar_autor(e)
            case "eliminar":
                eliminar_autor(e)

    def nuevo_autor(e):
        def guardar(e):
            if nombre.value!="":
                autor=Autor(nombre.value)
                bd.agregar_autor(autor)
                page.open(ft.SnackBar(ft.Text("Autor registrado exitosamente"),bgcolor="green"))
                page.close(ventana)
            else:
                page.open(ft.SnackBar(ft.Text("Ingrese todos los campos"),bgcolor="red"))
        nombre=ft.TextField(label="Nombre",autofocus=True,on_blur=lambda e:(setattr(nombre,"error_text","" if nombre.value else "Campo requerido"),nombre.update()))
        ventana=ft.AlertDialog(    
            title=ft.Text("Nuevo Autor"),
            content=nombre,
            actions=[ft.Button("Guardar",on_click=guardar,icon=ft.Icons.SAVE,tooltip="Guardar")],
        )
        page.open(ventana)
    

    def modificar_autor(e):
        autor=None
        def mod(e): 
            nonlocal autor
            autor.autor=nombre.value if nombre.value!="" else None

            try:
                bd.modificar_autor(autor)
                page.open(ft.SnackBar(ft.Text("Autor modificado exitosamente"),bgcolor="green"))
                page.close(dialogo)
                
            except Exception as x:
                page.open(ft.SnackBar(ft.Text(f"Error al modificar autor: {x}"),bgcolor="red"))
            page.update()

        com_mod=ft.Column([nombre:=ft.TextField(label="Nombre"),
            modificar:=ft.Button("Modificar",on_click=mod,icon=ft.Icons.EDIT)],tight=True,alignment=ft.MainAxisAlignment.CENTER)
        

        def seleccionada(e):
            nonlocal autor
            setattr(dialogo,"content",com_mod)
            dialogo.title=ft.Text("Modificar Autor")
            id_autor=int(autores.value.split(":")[0])
            autor=bd.buscar_autor(id_autor)
            nombre.value=autor.autor
            page.update()

        autores=ft.Dropdown(
            label="Autores",
            options=[ft.DropdownOption(f"{autor.id}:{autor.autor}",leading_icon=ft.Icons.PEOPLE) 
                     for autor in bd.listar_autores()],
            on_change=seleccionada,
            expand=True,width=250,leading_icon=ft.Icons.SEARCH,enable_filter=True,enable_search=True,editable=True,
        )
        dialogo=ft.AlertDialog(
            title=ft.Text("Buscar Autor"),
            content=ft.Column([autores],expand=True,tight=True),

        )
        page.open(dialogo)

    def eliminar_autor(e):
        autor=None

        def eliminar(e):
            nonlocal autor
            bd.eliminar_autor(autor.id)
            page.open(ft.SnackBar(ft.Text("Autor eliminado exitosamente"),bgcolor="green"))
            page.close(dialogo)
            page.update()

        def seleccionada(e):
            nonlocal autor
            dialogo.title=ft.Text("Eliminar Autor")
            id_autor=int(autores.value.split(":")[0])
            autor=bd.buscar_autor(id_autor)
            dialogo.content=ft.Row([ft.Icon(ft.Icons.ERROR_OUTLINE,size=45),ft.Text(f"¿Desea eliminar al autor {autor.autor}?",size=20,weight=ft.FontWeight.BOLD)])
            dialogo.actions=[ft.Button("Eliminar",on_click=eliminar,
                                       icon=ft.Icons.DELETE,tooltip="Eliminar")]
            page.update()

        autores=ft.Dropdown(
            label="Autores",
            options=[ft.DropdownOption(f"{autor.id}:{autor.autor}",leading_icon=ft.Icons.PEOPLE) 
                     for autor in bd.listar_autores()],
            on_change=seleccionada,
            expand=True,width=250,leading_icon=ft.Icons.SEARCH,enable_filter=True,enable_search=True,editable=True,
        )

        dialogo=ft.AlertDialog(
            title=ft.Text("Buscar Autor"),
            content=ft.Column([autores],expand=True,tight=True),

        )
        page.open(dialogo)
    control(e,fun)
