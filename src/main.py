import flet as ft
import theme
from screens.welcome import welcome_screen


def main(page: ft.Page):
    page.title = "VisionCare Connect"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.theme = theme.app_theme() 

    def get_started(e):
        print("Get Started button clicked!")

    page.add(ft.SafeArea(expand=True, content= welcome_screen(get_started)))

if __name__ == "__main__":
    ft.run(main)
