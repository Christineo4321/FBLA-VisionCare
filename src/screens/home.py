"""Home screen: first screen after welcome screen.
Will show volunteer's trip countdown, schedule, and reminders."""
import flet as ft
import theme

def home_screen() -> ft.Control:
    """Build and return Home screen."""
    title= ft.Text(
        "Home",
        size=28,
        weight = ft.FontWeight.BOLD,
        color = theme.Navy
    )
    message = ft.Text(
        "Your trips, schedule, and reminders will show up here.",
        size = 16,
        color = theme.GreyText,
    ) 
    return ft.Column(controls=[title, message], spacing =12)