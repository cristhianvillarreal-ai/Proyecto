import flet as ft

def main(page: ft.Page):
    page.title = "Juego del Gato"
    page.window_width = 400
    page.window_height = 00

    page.add(
        ft.Text("¡Bienvenido al Juego del Gato!", size=20, weight="bold")
    )

ft.app(target=main)