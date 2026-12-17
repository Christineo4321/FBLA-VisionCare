"""Profile screen: volunteer's personal info and settings.
Will show service history, total volunteer hours, 
and accessibility settings (larger text, high contrast, language)
"""
import flet as ft
import theme

def profile_screen() -> ft.Control:
    """Build and return Profile screen."""
    title = ft.Text("Profile", size = 28, weight=ft.FontWeight.BOLD,color = theme.Navy)
    message = ft.Text("Your info and settings will show up here.", size = 16, color = theme.GreyText)
    return ft.Column(controls = [title, message], spacing =12)