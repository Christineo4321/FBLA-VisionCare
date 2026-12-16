"""Vision Care brand colors, taken from logo and website"""
import flet

Navy = "#034163" #buttons, headings, text
Blue = "#359CD6" # icons and selected tab
DarkBlue = "#0C2835" #body text
GreyText = "#6E6F70" #secondary text
GreyBorder ="#A8A9AD" #borders
LightBg = "#F1F1F1" #background
Yellow = "#F3E177" #reminders and highlights
Red = "#E70000" #errors 

def app_theme() -> flet.Theme:
    return flet.Theme(
        color_scheme = flet.ColorScheme(
            primary = Navy,
            secondary = Blue,
            error = Red,
            surface= "#FFFFFF",
            on_surface = DarkBlue,
        ),
    )