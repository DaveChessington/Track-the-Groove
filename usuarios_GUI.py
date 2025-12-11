import flet as ft
import clases as cl
import funciones_bd as bd

def interfaz_usuarios(page:ft.Page):
    loading = ft.Container(
    content=ft.Column(
        [ft.ProgressRing()],
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    ),
    expand=True,
    alignment=ft.alignment.center,
    )

    def nuevo_usuario():
        def verificar():
            btn_guardar.disabled=not all(campo.value for campo in campos.controls if type(campo)==ft.TextField)
            page.update()

        def limpiar():
            for campo in campos.controls:
                if type(campo)==ft.TextField:
                    campo.value==""
            page.update()

        def guardar(e):
            nuevo=cl.Usuario(nombre=nombre.value,usuario=usuario.value,contrasena_plana=contraseña.value,email=email.value)
            page.add(loading)
            bd.agregar_usuario(nuevo)
            limpiar()
            tabla.rows=actualizar()
            page.open(ft.SnackBar(ft.Text("Usuario Registrado"),bgcolor="green"))
            page.remove(loading)
            page.update()

        nombre=ft.TextField(label="Nombre",icon=ft.Icons.DRIVE_FILE_RENAME_OUTLINE_SHARP,width=500,
                            on_blur=lambda e:
                            (setattr(nombre,"error_text","Campo requerido" if nombre.value=="" else None),verificar()))
        usuario=ft.TextField(label="Usuario",icon=ft.Icons.PERSON_PIN_ROUNDED,width=500,
                            on_blur=lambda e:
                            (setattr(usuario,"error_text","Campo requerido" if usuario.value=="" else None),verificar()))
        email=ft.TextField(label="Email",icon=ft.Icons.ALTERNATE_EMAIL,width=500,
                            on_blur=lambda e:
                            (setattr(email,"error_text","Campo requerido" if email.value=="" else None),verificar()))
        contraseña=ft.TextField(label="Contrseña",icon=ft.Icons.LOCK_PERSON,password=True,can_reveal_password=True,width=500,
                            on_blur=lambda e:
                            (setattr(contraseña,"error_text","Campo requerido" if contraseña.value=="" else None),verificar()))
        btn_guardar=ft.Button(text="Guardar",icon=ft.Icons.SAVE,disabled=True,on_click=guardar)
        campos=ft.Column([nombre,email,usuario,contraseña,btn_guardar])
        imagen=ft.Image(src="logo_bienvenida.png",height=350,width=350)
        contenido=ft.Column([ft.Text("Registrar Nuevo Usuario",weight=ft.FontWeight.BOLD,size=20),ft.Row([imagen,campos])])
        return contenido

    def modificar_usuario():
        def on_selected(e):
            act=bd.buscar_usuario(usuarios.value.split(":")[0])
            for i in col.controls:
                i.disabled=False
            eliminar_btn.disabled=False
            modificar.disabled=False
            nuevo_user.value=act.usuario
            nombre.value=act.nombre
            email.value=act.email
            fecha_reg.value=act.fecha_registro
            fecha_log_in.value=act.fecha_login
            page.update()

        def limpiar():
            for i in col.controls:
                i.value="" if type(i)==ft.TextField else None
            page.update()

        def mod_user(e):
            usuario=cl.Usuario(
                usuario=usuarios.value.split(":")[0],
                nombre=nombre.value,
                email=email.value
            )
            new_user=nuevo_user.value
            page.add(loading)
            try:
                bd.actualizar_usuario(usuario,new_user)
                page.open(ft.SnackBar(ft.Text("Usuario Actualizado exitosamente"),bgcolor="green"))
                limpiar()
                setattr(tabla,"rows",actualizar())
            except Exception as ex:
                page.open(ft.SnackBar(ft.Text(f"Error al Actualizar:{ex}"),bgcolor="red"))
            page.remove(loading)

        def eliminar(e):
            banner = ft.Banner(
            bgcolor=ft.Colors.AMBER_100,
            leading=ft.Icon(ft.Icons.WARNING_AMBER_ROUNDED, color=ft.Colors.AMBER, size=40),
            content=ft.Text(
                value=f"Está Seguro de que Quiere Eliminar permanentemente al Usuario {usuarios.value.split(':')[0]}?",
                color=ft.Colors.BLACK,
            ),
            actions=[
                ft.TextButton(
                    text="Eliminar",icon=ft.Icons.DELETE,on_click=lambda e:(bd.eliminar_usuario(usuarios.value.split(":")[0]),setattr(tabla,"rows",actualizar()),page.close(banner),page.update())
                ),
                ft.TextButton(
                    text="Cancel",icon=ft.Icons.CANCEL,on_click=lambda e:page.close(banner)
                ),
            ],
        )
            page.open(banner)

        usuarios=ft.Dropdown(label="Usuarios",leading_icon=ft.Icons.SUPERVISED_USER_CIRCLE,options=[ft.DropdownOption(f"{us.usuario}:{us.nombre}") for us in bd.listar_usuarios()],on_change=on_selected)
        nuevo_user=ft.TextField(label="Usuario",disabled=True,icon=ft.Icons.PERSON_ADD)
        nombre=ft.TextField(label="Nombre",disabled=True,icon=ft.Icons.DRIVE_FILE_RENAME_OUTLINE_SHARP)
        email=ft.TextField(label="email",disabled=True,icon=ft.Icons.EMAIL)
        fecha_reg=ft.TextField(label="Fecha de registro",read_only=True,icon=ft.Icons.DATE_RANGE)
        fecha_log_in=ft.TextField(label="Ultimo Log In",read_only=True,icon=ft.Icons.DATE_RANGE)
        modificar=ft.Button("Modificar",icon=ft.Icons.EDIT,disabled=True,on_click=mod_user)
        eliminar_btn=ft.Button("Eliminar",icon=ft.Icons.DELETE,disabled=True,on_click=eliminar)
        imagen=ft.Image(src="logo_bienvenida.png",height=350,width=350)
        campos=ft.Column([ft.Text("Modificar Usuario",size=20,weight=ft.FontWeight.BOLD),ft.Row([imagen,col:=ft.Column([usuarios,nuevo_user,nombre,email,fecha_reg,fecha_log_in,ft.Row([modificar,eliminar_btn])])])])
        return campos

    def actualizar():
        def modificar(usuario:cl.Usuario):
            def verify(e):
                if cont.value is None:
                    cont.error_text="Campo Requerido"
                elif ver.value is None:
                    ver.error_text="Campo Requerido"
                elif cont.value==ver.value:
                    but.disabled=False
                else:
                    cont.error_text=None
                    ver.error_text=None
                    ver.error_text="Las contraseñas no Coinciden"

                page.update()
            def mod(e):
                nuevo=cl.Usuario(usuario=usuario.usuario,contrasena_plana=cont.value)
                page.add(loading)
                bd.actualizar_usuario(nuevo)
                page.open(ft.SnackBar(ft.Text("Contraseña Modificada"),bgcolor="green"))
                page.close(dialogo)
                page.remove(loading)
                page.update()

            print(usuario)
            campos=ft.Column([cont:=ft.TextField(label="Nueva Contraseña",password=True,can_reveal_password=True,on_blur=verify),ver:=ft.TextField(label="verificar",password=True,can_reveal_password=True),],tight=True)
            dialogo=ft.AlertDialog(title=ft.Text(f"Modificar Contraseña {usuario.nombre}"),
                                   content=campos,
                                   actions=[but:=ft.Button("Modificar",on_click=mod,disabled=True)])
            page.open(dialogo)

        rows=[ft.DataRow([
            ft.DataCell(ft.Text(user.id)),
            ft.DataCell(ft.Text(user.nombre)),
            usuario:=ft.DataCell(ft.Text(user.usuario)),
            ft.DataCell(ft.Text(user.email)),
            ft.DataCell(ft.Text(user.fecha_registro)),
            ft.DataCell(ft.Text(user.fecha_login)),
            ft.DataCell(ft.IconButton(ft.Icons.EDIT,on_click=lambda e, u=user: modificar(u))),]
        ) for user in bd.listar_usuarios()]
        return rows

    def mostrar_tabla():
        titulo=ft.Text("Lista de Usuarios",weight=ft.FontWeight.BOLD,size=20)
        columns=[ft.DataColumn(ft.Text("id Usuario")),ft.DataColumn(ft.Text("Nombre")),ft.DataColumn(ft.Text("Usuario")),
                ft.DataColumn(ft.Text("Email")),ft.DataColumn(ft.Text("Fecha de Registro")),ft.DataColumn(ft.Text("Última Sesión")),
                ft.DataColumn(ft.Text("Contraseña"))]
        global tabla
        tabla=ft.DataTable(columns=columns,rows=actualizar())
        
        content=ft.Container(
            content=ft.Column([titulo,tabla],scroll=ft.ScrollMode.AUTO)
        )
        return content

    tabs=ft.Tabs(
        tabs=[
            ft.Tab("Nuevo",icon=ft.Icons.NEW_LABEL,content=nuevo_usuario()),
            ft.Tab("Consultas",icon=ft.Icons.EDIT,content=modificar_usuario()),
            ft.Tab("Usuarios",icon=ft.Icons.SUPERVISED_USER_CIRCLE,content=mostrar_tabla())
        ]
    )
    return tabs