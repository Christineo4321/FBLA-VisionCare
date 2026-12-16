import flet as ft
import theme

def prepare_screen() -> ft.Control:
    title = ft.Text("Prepare", size = 28, weight=ft.FontWeight.BOLD,color = theme.Navy)
    message = ft.Text("Travel tips and FAQs will show up here.", size = 16, color = theme.GreyText)
    return ft.Column(controls = [title, message], spacing =12)