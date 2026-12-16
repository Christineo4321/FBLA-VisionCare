import flet as ft
import theme

def trips_screen() -> ft.Control:
    title = ft.Text("Trips", size = 28, weight=ft.FontWeight.BOLD,color = theme.Navy)
    message = ft.Text("Upcoming trips will show up here.", size = 16, color = theme.GreyText)
    return ft.Column(controls = [title, message], spacing =12)