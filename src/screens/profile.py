import flet as ft
import theme

def profile_screen() -> ft.Control:
    title = ft.Text("Profile", size = 28, weight=ft.FontWeight.BOLD,color = theme.Navy)
    message = ft.Text("Your info and settings will show up here.", size = 16, color = theme.GreyText)
    return ft.Column(controls = [title, message], spacing =12)