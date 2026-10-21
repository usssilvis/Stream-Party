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

# ctk.set_appearance_mode("system") # Modes: "system" (default), "dark", "light"
# ctk.set_default_color_theme("blue") # Themes: "blue" (default), "green", "dark-blue"

class App(ctk.CTk):
    def __init__(self):
        self.load_user_settings()
        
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
        theme_submenu = mode_dropdown.add_submenu("Color Theme")
        theme_submenu.add_option("Blue", command=lambda: self.change_color_theme("Blue"))
        theme_submenu.add_option("Green", command=lambda: self.change_color_theme("Green"))
        theme_submenu.add_option("Dark Blue", command=lambda: self.change_color_theme("Dark Blue"))

    def change_mode(self, mode):
        if mode == "Light Mode":
            ctk.set_appearance_mode("light")
            settings.update({"appearance_mode": "light"})
            self.save_user_settings()
        elif mode == "Dark Mode":
            ctk.set_appearance_mode("dark")
            settings.update({"appearance_mode": "dark"})
            self.save_user_settings()

    def change_color_theme(self, theme):
        if theme == "Blue":
            ctk.set_default_color_theme("blue")
            settings.update({"color_theme": "blue"})
            self.save_user_settings()
        elif theme == "Green":
            ctk.set_default_color_theme("green")
            settings.update({"color_theme": "green"})
            self.save_user_settings()
        elif theme == "Dark Blue":
            ctk.set_default_color_theme("dark-blue")
            settings.update({"color_theme": "dark-blue"})
            self.save_user_settings()

    def load_user_settings(self):
        try:
            with open("user_settings.json", "r") as f:
                global settings
                settings = json.load(f)
                # Apply settings to the app
                if "appearance_mode" in settings:
                    ctk.set_appearance_mode(settings["appearance_mode"])
                else:
                    ctk.set_appearance_mode("system")  # Default to system mode if not specified
                if "color_theme" in settings:
                    ctk.set_default_color_theme(settings["color_theme"])
                else:
                    ctk.set_default_color_theme("blue")  # Default to blue theme if not specified
        except FileNotFoundError:
            # If the file doesn't exist, create it with default settings
            default_settings = {
                "appearance_mode": "system",
                "color_theme": "blue"
            }
            with open("user_settings.json", "w") as f:
                json.dump(default_settings, f, indent=4)

    def save_user_settings(self):
        with open("user_settings.json", "w") as f:
            json.dump(settings, f, indent=4)


app = App()
app.mainloop()