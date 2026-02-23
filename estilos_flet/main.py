import flet as ft

def main(page: ft.Page):
    page.title = "Flet - Manejo de estilos"
    page.window.min_width = 900
    page.window.min_height = 600

 

    estilo_texto1 = ft.TextStyle(
        bgcolor="#f6e7af",
        color="#2856b3",
        size=28,
        weight=ft.FontWeight.BOLD,
        font_family="Arial"
    )

    estilo_texto2 = ft.TextStyle(
        bgcolor="#d4f1f4",
        color="#1b6ca8",
        size=24,
        weight=ft.FontWeight.W_600,
        font_family="Calibri",
        italic=True
    )

    estilo_texto3 = ft.TextStyle(
        bgcolor="#fde2e4",
        color="#9d0208",
        size=22,
        weight=ft.FontWeight.NORMAL,
        font_family="Times New Roman",
        decoration=ft.TextDecoration.UNDERLINE
    )

   

    texto1 = ft.Text("Arriba", style=estilo_texto1)
    texto2 = ft.Text("Medio", style=estilo_texto2)
    texto3 = ft.Text("Abajo", style=estilo_texto3)

    page.add(texto1, texto2, texto3)


ft.app(target=main)