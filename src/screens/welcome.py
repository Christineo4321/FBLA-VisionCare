"""Welcome screen: the first screen people see when they open the app.
Shows the VisionCare USA logo, app name, short tagline,
and button that opens the main app.
"""

import flet as ft
import theme

def welcome_screen(on_get_started) -> ft.Control:
    """Build and return Welcome screen."""
    logo = ft.Image(src = "logo.png", width =400)
    app_name = ft.Text(
        "VisionCare Connect",
        size = 28,
        weight=ft.FontWeight.BOLD,
        color=theme.Navy,
    )
    starting_phrase = ft.Text(
        "Everything you need, all in one place.",
        size = 16,
        color= theme.GreyText,
        text_align= ft.TextAlign.CENTER,
    )

    #Fills button on screen so users know what to click
    start_button = ft.FilledButton("Get Started", on_click=on_get_started)

    #Container fills entire screen and centers column inside it
    #Column stacks logo, name, tagline, and button
    return ft.Container(
        content=ft.Column(
            controls= [logo, app_name, starting_phrase, start_button],
            alignment = ft.MainAxisAlignment.CENTER,
            horizontal_alignment =ft.CrossAxisAlignment.CENTER,
            spacing = 20,
        ),
        alignment = ft.Alignment.CENTER,
        expand = True,
    )
