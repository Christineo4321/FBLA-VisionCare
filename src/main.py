"""VisionCare Connect: app starting point.

Starts the app, shows the welcome screen, and controls navigation between tabs.
The navigation adapts to the window size: a side menu on wider screens (ex. desktop,
tablet) and a bottom bar on narrower screens (ex. phones).
"""

import flet as ft
import theme
from screens.welcome import welcome_screen
from screens.home import home_screen
from screens.prepare import prepare_screen
from screens.profile import profile_screen
from screens.trips import trips_screen

#The width where the layout switches between phone style and desktop style
#This length (700 pixels) is wider than phones but narrower than most tablets and computers
screen_width = 700

#Shows every tab in the app
Tabs = [
    ("Home", ft.Icons.HOME, home_screen),
    ("Trips", ft.Icons.FLIGHT, trips_screen),
    ("Prepare", ft.Icons.INFO, prepare_screen),
    ("Profile", ft.Icons.PERSON, profile_screen),
]

def main(page: ft.Page):
    """Set up the app and show the welcome screen."""
    page.title = "VisionCare Connect"
    page.theme_mode = ft.ThemeMode.LIGHT
    #The brand's colors are applied to every screen
    page.theme = theme.app_theme() 

    #Information that the app keeps track of while its open
    current = {
        "started": False, #True when the user clicks "Get Started" button
        "tab":0, # Index of the selected tab (0 = Home tab)
        "wide": False, #True when the window is wide enough for the side menu
    }
    def is_wide() -> bool:
        """Return True if the window is wide enough for the desktop layout"""
        return (page.width or 0)>= screen_width

    def go_to_tab(index: int):
        """Switch to the selected tab and update screen as needed"""
        current["tab"] = index
        show_app()

    def show_app():
        """Show selected tab that corresponds with window size"""
        #Clear old screen and menus before updating with new screen
        page.clean()
        page.navigation_bar = None
        current["wide"] = is_wide()

        #Look up function for selected tab and build screen
        build_screen = Tabs[current["tab"]][2]
        screen = ft.Container(content=build_screen(), padding = 16, expand=True)

        if current["wide"]:
            #Desktop layout: side menu on left and screen on right
            side_menu = ft.NavigationRail(
                selected_index = current["tab"], #Highlights current lab
                label_type = ft.NavigationRailLabelType.ALL, #Show text under every icon
                destinations =[
                    ft.NavigationRailDestination(icon= icon, label=label)
                    for label, icon, _ in Tabs
                ],
                on_change = lambda e: go_to_tab(e.control.selected_index),
            )
            layout = ft.Row(
                controls = [side_menu, ft.VerticalDivider(width=1), screen],
                expand = True,
            )
            page.add(ft.SafeArea(expand=True, content= layout))
        else:
            #Phone layout: menu bar on bottom
            page.navigation_bar = ft.NavigationBar(
                selected_index = current["tab"],
                destinations =[
                    ft.NavigationBarDestination(icon = icon, label= label)
                    for label, icon, _ in Tabs
                ],
                on_change = lambda e: go_to_tab(e.control.selected_index),
            )
            page.add(ft.SafeArea(expand = True, content=screen))

        page.update()

    def on_resize(e):
        """Switch between desktop and phone layout"""
        if current["started"] and is_wide() != current["wide"]:
            show_app()

    def get_started(e):
        """Leave the welcome screen and open main app"""
        current["started"] = True
        show_app()

    page.on_resize = on_resize
    page.add(ft.SafeArea(expand = True, content = welcome_screen(get_started)))

#Start app when file is run         
if __name__ == "__main__":
    ft.run(main)
