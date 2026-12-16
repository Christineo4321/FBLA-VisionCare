import flet as ft
import theme

def welcome_screen(on_get_started) -> ft.Control:
    logo = ft.Image(src = "logo.png", width =220)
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

    start_button = ft.FilledButton("Get Started", on_click=on_get_started)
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
