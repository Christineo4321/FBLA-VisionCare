"""Prepare screen: help volunteers prepare for their trips.
Will show destination guide (currency, power plugs, SIM cards),
the packing list, the FAQ, and the travel Q&A assistant."""
import flet as ft
import theme

def prepare_screen() -> ft.Control:
    """Build and return Prepare screen."""
    title = ft.Text("Prepare", size = 28, weight=ft.FontWeight.BOLD,color = theme.Navy)
    message = ft.Text("Travel tips and FAQs will show up here.", size = 16, color = theme.GreyText)
    return ft.Column(controls = [title, message], spacing =12)