import flet as ft
import funciones_bd as bd
import clases as cl

def interfaz_categorias(page:ft.Page):
    loading = ft.Container(
    content=ft.Column(
        [ft.ProgressRing()],
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    ),
    expand=True,
    alignment=ft.alignment.center,
)
    
    def editar(cat):
        dialogo=ft.AlertDialog(
            title=ft.Text("Editar Nombre"),
            content=(cont:=ft.TextField(label="Categoría",value=cat.categoria)),
            actions=[ft.Button("Editar",icon=ft.Icons.EDIT,
                               on_click=lambda e:(bd.modificar_categoria(cat,cont.value),
                               page.open(ft.SnackBar(ft.Text("Nombre actualizado"),bgcolor="green"),),
                               page.close(dialogo),setattr(tarjetas,"controls",gen_cards()),page.update())
                               )]
        )
        page.open(dialogo)
    
    def eliminar(cat):
        page.add(loading)
        banner = ft.Banner(
            bgcolor=ft.colors.AMBER_100,
            leading=ft.Icon(ft.icons.WARNING_AMBER_ROUNDED, color=ft.colors.AMBER, size=40),
            content=ft.Text(
                value=f"Está seguro de que quiere eliminar la categoría {cat.categoria} con clave {cat.id}? Esta acción es permanente.",
                color=ft.colors.BLACK,
            ),
            actions=[
                ft.TextButton(
                    text="Eliminar", icon=ft.icons.DELETE,
                    on_click=lambda e: (bd.eliminar_categoria(cat.id), page.close(banner),setattr(tarjetas,"controls",gen_cards()),page.update())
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

    def gen_cards():
        cards=[]
        for cat in bd.listar_categorias():
            card=ft.Card(
                content=ft.Container(
                    content=ft.Row([
                        ft.ListTile(title=ft.Text(f"{cat.categoria.title()}",weight=ft.FontWeight.BOLD),
                                    subtitle=ft.Text("Categoría de Track The Groove"),
                                    leading=ft.Icon(ft.Icons.ALBUM),
                                    width=350
                                    ),
                        ft.IconButton(icon=ft.Icons.EDIT,on_click=lambda e,c=cat:editar(c)),
                        ft.IconButton(icon=ft.Icons.DELETE,on_click=lambda e,c=cat:eliminar(c))
                        ],expand=True
                    ),
                    width=500,
                    padding=15,
                ),
                shadow_color=ft.Colors.ON_SURFACE_VARIANT,
            )
            cards.append(card)
        rows=[]
        for i in range(0, len(cards), 2):
            fila = [cards[i]]
            if i + 1 < len(cards):
                fila.append(cards[i + 1])
            rows.append(ft.Row(fila,expand=True))
        return rows
    
    def agregar(e):
        dialogo=ft.AlertDialog(
            title=ft.Text("Nueva Categoría"),
            content=(cont:=ft.TextField(label="Categoría")),
            actions=[ft.Button("Añadir",icon=ft.Icons.ADD,
                               on_click=lambda e:(bd.agregar_categoria(cl.Categoria(cont.value)),
                               page.open(ft.SnackBar(ft.Text("Categoría Agregada"),bgcolor="green")),
                               page.close(dialogo),setattr(tarjetas,"controls",gen_cards()),page.update())
                               )]
        )
        page.open(dialogo)

    agregar_btn=ft.Button("Agregar",icon=ft.Icons.ADD,on_click=agregar)
    controles=[ft.Text("Categorías",weight=ft.FontWeight.BOLD,size=20),
            tarjetas:=ft.Column(gen_cards(),alignment=ft.MainAxisAlignment.CENTER,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER),agregar_btn]
    return ft.Column(controles,scroll=ft.ScrollMode.AUTO,expand=True)   

