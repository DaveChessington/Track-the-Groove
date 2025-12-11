import flet as ft
import os

import funciones_bd as bd
import sys


from productos_GUI import interfaz_productos,nuevo_producto
from sucursales_GUI import interfaz_sucursales
from registros_GUI import interfaz_registros
from inventario_GUI import interfaz_inventario
from usuarios_GUI import interfaz_usuarios
from categorias_GUI import interfaz_categorias
from tipos_GUI import interfaz_tipos
from autores_GUI import interfaz_autores
from graficas_GUI import interfaz_graficas

def main(page: ft.Page):
    page.title="Track The groove - Menú principal"
    icon_path=os.path.abspath("icono.ico")
    page.window.icon = icon_path

    loading = ft.Container(
    content=ft.Column(
        [ft.ProgressRing()],
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    ),
    expand=True,
    alignment=ft.alignment.center,
)

    def change_theme(e):
        if e.control.value:
            page.theme_mode = ft.ThemeMode.DARK
            mode.label="Modo claro"
        else:   
            page.theme_mode=ft.ThemeMode.LIGHT
            mode.label="Modo oscuro"
        page.update()

    mode=ft.Switch(
        label="Modo claro",
        value=True,
        on_change=change_theme,
    )
   

    # Configuración de la barra de navegación y el contenido principal
    def control(e):
        match rail.selected_index:
            case 0:
                page.add(loading)
                contenido.clean()
                contenido.content=interfaz_productos(page)
                page.remove(loading)
            case 1:
                page.add(loading)
                contenido.clean()
                contenido.content=interfaz_registros(page)
                page.remove(loading)
            case 2:
                page.add(loading)
                contenido.clean()
                contenido.content=interfaz_inventario(page)
                page.remove(loading)
            case 3:
                page.add(loading)
                contenido.clean()
                contenido.content=interfaz_usuarios(page)
                page.remove(loading)
            case 4:
                page.add(loading)
                contenido.clean()
                contenido.content=interfaz_graficas(page)
                page.remove(loading)
        page.update()

    page.appbar = ft.AppBar(
        leading=ft.Icon(ft.Icons.MUSIC_NOTE),
        leading_width=40,
        title=ft.Text("Track The Groove"),
        center_title=False,
        bgcolor=ft.Colors.SURFACE_CONTAINER_HIGHEST,
        actions=[
            mode,
            #ft.IconButton(ft.Icons.WB_SUNNY_OUTLINED),
            #ft.IconButton(ft.Icons.SETTINGS,tooltip="Usuarios"),
            ft.PopupMenuButton(
                items=[
                    ft.PopupMenuItem(icon=ft.Icons.LIBRARY_MUSIC_OUTLINED,text="Categoria",on_click=lambda e:
                                     (contenido.clean(),setattr(contenido,"content",interfaz_categorias(page)),page.update())),
                    ft.PopupMenuItem(icon=ft.Icons.QUEUE_MUSIC,text="Tipos y Formatos", on_click=lambda e: 
                                     (contenido.clean(),setattr(contenido,"content",interfaz_tipos(page)),page.update())),
                ],
                icon=ft.Icons.SETTINGS,tooltip="Opciones",
            ),
            
            ft.PopupMenuButton(
                items=[
                    ft.PopupMenuItem(icon=ft.Icons.ADD_BUSINESS,text="Nueva Sucursal",on_click=lambda e: interfaz_sucursales(e,page,"nueva")),
                    ft.PopupMenuItem(icon=ft.Icons.EDIT,text="Modificar Sucursal", on_click=lambda e: interfaz_sucursales(e,page,"modificar")),
                    ft.PopupMenuItem(icon=ft.Icons.DELETE,text="Borrar Sucursal",on_click=lambda e: interfaz_sucursales(e,page,"eliminar")),

                    ft.PopupMenuItem(icon=ft.Icons.PERSON_ADD,text="Nuevo Autor",on_click=lambda e: interfaz_autores(e,page,"nueva")),
                    ft.PopupMenuItem(icon=ft.Icons.EDIT,text="Modificar Autor", on_click=lambda e: interfaz_autores(e,page,"modificar")),
                    ft.PopupMenuItem(icon=ft.Icons.DELETE,text="Borrar Autor",on_click=lambda e: interfaz_autores(e,page,"eliminar")),
                ],tooltip="Sucursal",
            ),
        ],
    )
    rail = ft.NavigationRail(
        label_type=ft.NavigationRailLabelType.ALL,
        min_width=100,
        min_extended_width=400,
        leading=ft.FloatingActionButton(
            icon=ft.Icons.ADD, text="Agregar \nProducto", on_click=lambda e:nuevo_producto(page=page)
        ),
        group_alignment=-0.9,
        destinations=[
            ft.NavigationRailDestination(
                icon=ft.Icons.INVENTORY_2,
                selected_icon=ft.Icons.CIRCLE_ROUNDED,
                label="Productos",
            ),
            ft.NavigationRailDestination(
                icon=ft.Icons.COMPARE_ARROWS,
                selected_icon=ft.Icons.CIRCLE_ROUNDED,
                label="Registros",
            ),
            ft.NavigationRailDestination(
                icon=ft.Icon(ft.Icons.LIST),
                selected_icon=ft.Icons.CIRCLE_ROUNDED,
                label="Inventario",
            ),
            ft.NavigationRailDestination(
                icon=ft.Icons.BUSINESS,
                selected_icon=ft.Icons.CIRCLE_ROUNDED,
                label="Usuarios",
            ),
            ft.NavigationRailDestination(
                icon=ft.Icons.CURRENCY_EXCHANGE,
                selected_icon=ft.Icons.CIRCLE_ROUNDED,
                label="Estadísticas",#Graficas
            ),
            
        ],
        on_change=control
    )
    contenido=ft.Container(
            content=ft.Column(
                    [ft.Text("Bienvenido al menu principal de Track The Groove,\nseleccione una opción para comenzar",size=20,weight=ft.FontWeight.BOLD)],
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
            expand=True,
            )
    page.add(
            ft.Row(
                    [
                        ft.Container(rail,height=1200),
                        ft.VerticalDivider(width=1),
                        contenido
                    ], expand=True,
                )
    )

ft.app(main)