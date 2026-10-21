import math
import tkinter as tk # https://docs.python.org/3/library/tkinter.html
import customtkinter as ctk # https://customtkinter.tomschimansky.com/documentation/
import json # https://docs.python.org/3/library/json.html
import CTkMenuBar 

# Create top bar menu
## Conversions menu for bits, subs, other? to $ (support multiple currencies) - save to user_settings.json
## Allow for saving of recurring goals and milestones
## Create window for creating new goals and milestones
# Main window for displaying goals and milestones
## Sliders/numeric values for progress tracking - easy to update
## If no goals or milestones, display a sample set of goals and milestones to get started
# Support dark mode and light mode - save to user_settings.json
## Default color theme cannot be changed while running, but can be changed in user_settings.json and will be applied on next run
# Possibly build an installer instead of converting to exe with pyinstaller

ctk.set_appearance_mode("system") # Modes: "system" (default), "dark", "light"
ctk.set_default_color_theme("blue") # Themes: "blue" (default), "green", "dark-blue"

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Stream Party")
        self.geometry("1200x800")
        self.minsize(800, 600)
        self.resizable(True, True)


        menu_bar = CTkMenuBar.CTkMenuBar(self)
        settings_button = menu_bar.add_cascade("Settings")
        mode_dropdown = CTkMenuBar.CustomDropdownMenu(widget=settings_button)
        mode_submenu = mode_dropdown.add_submenu("Appearance Mode")
        mode_submenu.add_option("Light Mode", command=lambda: self.change_mode("Light Mode"))
        mode_submenu.add_option("Dark Mode", command=lambda: self.change_mode("Dark Mode"))

    def change_mode(self, mode):
        if mode == "Light Mode":
            ctk.set_appearance_mode("light")
        elif mode == "Dark Mode":
            ctk.set_appearance_mode("dark")


app = App()
app.mainloop()