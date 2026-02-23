import flet as ft

#Bryan de jesus santiago gutierrez

def main(page: ft.Page):
    page.title = "Proyecto Estilos Flet"
    page.window.min_width = 900
    page.window.min_height = 600
    page.bgcolor = "#c0dfff"


    estilo_texto1 = ft.TextStyle(
        size=32,
            weight=ft.FontWeight.BOLD,
        color="#1e3a8a",
        bgcolor="#dbeafe",
        font_family="Arial"
    )

    estilo_texto2 = ft.TextStyle(
            size=28,
        weight=ft.FontWeight.W_600,
        color="#065f46",
        bgcolor="#d1fae5",
        font_family="Verdana",
        italic=True
    )

    estilo_texto3 = ft.TextStyle(
        size=24,
        weight=ft.FontWeight.W_400,
        color="#8e3416",
            bgcolor="#ffedd5",
        font_family="Courier New"
    )


    texto1 = ft.Text("Texto 1: Encabezado", style=estilo_texto1)
    texto2 = ft.Text("Texto 2: Subtítulo es un titulo más explicativo que el titulo", style=estilo_texto2)
    texto3 = ft.Text("Texto 3: Descripción para el contenido de lo que trata del texto", style=estilo_texto3)

    contenedor = ft.Column(
        [
            texto1,
            texto2,
            texto3
        ],
        alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
    )

    page.add(contenedor)

ft.run(main)