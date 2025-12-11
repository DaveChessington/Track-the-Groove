import flet as ft
import funciones_bd as bd
import clases as cl

def interfaz_tipos(page:ft.Page):
    loading = ft.Container(
    content=ft.Column(
        [ft.ProgressRing()],
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    ),
    expand=True,
    alignment=ft.alignment.center,
)
    
    def editar(tipo):
        dialogo=ft.AlertDialog(
            title=ft.Text("Editar Nombre"),
            content=(cont:=ft.TextField(label="Tipo o Formato",value=tipo.tipo)),
            actions=[ft.Button("Editar",icon=ft.Icons.EDIT,
                               on_click=lambda e:(bd.modificar_tipo(tipo,cont.value),
                               page.open(ft.SnackBar(ft.Text("Nombre actualizado"),bgcolor="green"),),
                               page.close(dialogo),setattr(tarjetas,"controls",gen_cards()),page.update())
                               )]
        )
        page.open(dialogo)
    
    def eliminar(tipo):
        page.add(loading)
        banner = ft.Banner(
            bgcolor=ft.colors.AMBER_100,
            leading=ft.Icon(ft.icons.WARNING_AMBER_ROUNDED, color=ft.colors.AMBER, size=40),
            content=ft.Text(
                value=f"Está seguro de que quiere eliminar la categoría {tipo.tipo} con clave {tipo.id}? Esta acción es permanente.",
                color=ft.colors.BLACK,
            ),
            actions=[
                ft.TextButton(
                    text="Eliminar", icon=ft.icons.DELETE,
                    on_click=lambda e: (bd.eliminar_tipo(tipo.id), page.close(banner),setattr(tarjetas,"controls",gen_cards()),page.update())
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
        for tipo in bd.listar_tipos():
            card=ft.Card(
                content=ft.Container(
                    content=ft.Row([
                        ft.ListTile(title=ft.Text(f"{tipo.tipo.title()}",weight=ft.FontWeight.BOLD),
                                    subtitle=ft.Text("Tipo de Formato de Track The Groove"),
                                    leading=ft.Icon(ft.Icons.ALBUM),
                                    width=350
                                    ),
                        ft.IconButton(icon=ft.Icons.EDIT,on_click=lambda e, t=tipo:editar(t)),
                        ft.IconButton(icon=ft.Icons.DELETE,on_click=lambda e,t=tipo:eliminar(t))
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
                               on_click=lambda e:(bd.agregar_tipo(cl.Tipo(cont.value)),
                               page.open(ft.SnackBar(ft.Text("Categoría Agregada"),bgcolor="green")),
                               page.close(dialogo),setattr(tarjetas,"controls",gen_cards()),page.update())
                               )]
        )
        page.open(dialogo)

    agregar_btn=ft.Button("Agregar",icon=ft.Icons.ADD,on_click=agregar)
    controles=[ft.Text("Formatos y Tipos",weight=ft.FontWeight.BOLD,size=20),
            tarjetas:=ft.Column(gen_cards(),alignment=ft.MainAxisAlignment.CENTER,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER),agregar_btn]
    return ft.Column(controles,scroll=ft.ScrollMode.AUTO,expand=True)   