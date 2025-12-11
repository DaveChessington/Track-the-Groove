import flet as ft
import os
import subprocess
import time
import sys #módulo que proporciona acceso a ciertas variables y funciones del intérprete

from funciones_bd import *

def main(page:ft.Page):
    page.title="Track The Groove-Log in"
    icon_path=os.path.abspath("icono.ico")
    page.window.icon = icon_path
    page.update()
    page.window.resizable=False
    page.window.height=500
    page.window.width=400
    def verificar_campos(e):
        if user.value!="" and password.value!="":
            log_in.disabled=False
            page.update()
        else:
           log_in.disabled=True
           page.update()  
    def login(e):
        #verificar que el usuario exista en la base de datos y que la contraseña sea correcta
        users=[user.usuario for user in listar_usuarios()]
        terminar=False
        if user.value not in users:
            user.error_text="Usuario incorrecto"
            aviso = ft.SnackBar(ft.Text("Datos Incorrectos"),bgcolor="red")
            page.open(aviso)
            page.update()
        
        else:
            user.error_text=""
            user.update()

            otro_usuario=Usuario(usuario=user.value,contrasena_plana=password.value,fecha_login=datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
            if verificar_usuario(otro_usuario):
                actualizar_usuario(otro_usuario)
                user.value=""
                password.value=""
                user.error_text=""
                user.update()
                password.error_text=""
                password.update()
                aviso = ft.SnackBar(ft.Text("Datos correctos"),bgcolor="green")
                page.open(aviso)
                page.update()
                # Abrir la interfaz de Track The Groove
                time.sleep(1)
                menu_path=os.path.relpath("interfaz_track_the_groove.py")
                print(menu_path)
                # Verifica que el archivo existe
                if os.path.exists(menu_path):
                    # Ejecuta el script con el mismo intérprete, sin errores por espacios
                    subprocess.Popen([sys.executable, menu_path])
                    terminar=True
                #subprocess.Popen(f"python {menu_path}", shell=True)
                else:
                    aviso = ft.SnackBar(ft.Text("Error"),bgcolor="red")
                    page.open(aviso)

            else:
                password.error_text="Contraseña incorrecta"
                aviso = ft.SnackBar(ft.Text("Datos Incorrectos"),bgcolor="red")
                page.open(aviso)
                page.update()
        
        if terminar:
            time.sleep(0.5)
            page.window.close()   

        
    bienvenida=ft.Text(value="Bienvenid@",size=25)
    logo=ft.Image(src="logo_bienvenida.png", width=170, height=170)
    user=ft.TextField(label="Usuario",icon=ft.Icon(ft.Icons.PERSON),
                      hint_text="Nombre de usuario",on_change=verificar_campos,
                      autofocus=True)
    password=ft.TextField(label="Contraseña",icon=ft.Icon(ft.Icons.LOCK),
                          can_reveal_password=True,password=True,
                          hint_text="Ingrese contraseña",on_change=verificar_campos)
    log_in=ft.Button(text="Ingresar",tooltip="Iniciar Sesión", disabled=True,on_click=login)
    page.add(ft.Column(
        [bienvenida,logo,user,password,log_in],
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER
    ))

ft.app(main)