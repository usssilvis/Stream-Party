import math
import tkinter as tk # https://docs.python.org/3/library/tkinter.html
import customtkinter as ctk # https://customtkinter.tomschimansky.com/documentation/
import json # https://docs.python.org/3/library/json.html
import CTkMenuBar # https://pypi.org/project/CTkMenuBar/

# Create top bar menu
## Conversions menu for bits, subs, other? to $ (support multiple currencies) - save to user_settings.json
## Allow for saving of recurring goals and milestones
## Create window for creating new goals and milestones
# Main window for displaying goals and milestones
## Sliders/numeric values for progress tracking - easy to update
## If no goals or milestones, display a sample set of goals and milestones to get started
# Possibly build an installer instead of converting to exe with pyinstaller

class MenuDropdown():
    def __init__(self, widget, name, options, method):
        submenu = widget.add_submenu(name)
        for option in options:
            submenu.add_option(option, command=lambda opt=option: method(opt))

appearance_themes = {
    "Light Mode": "light",
    "Dark Mode": "dark",
    "Blue": "blue",
    "Green": "green",
    "Dark Blue": "dark-blue"
}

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
        settings_dropdown = CTkMenuBar.CustomDropdownMenu(widget=settings_button)
        mode_submenu = MenuDropdown(widget=settings_dropdown, name="Appearance Mode", options=["Light Mode", "Dark Mode"], method=self.change_mode)
        theme_submenu = MenuDropdown(widget=settings_dropdown, name="Color Theme", options=["Blue", "Green", "Dark Blue"], method=self.change_color_theme)
        currency_submenu = MenuDropdown(widget=settings_dropdown, name="Currency Symbol", options=["$", "€", "£"], method=self.change_currency_symbol)

    def change_mode(self, mode):
        ctk.set_appearance_mode(appearance_themes[mode])
        settings.update({"appearance_mode": appearance_themes[mode]})
        self.save_user_settings()

    def change_color_theme(self, theme):
        ctk.set_default_color_theme(appearance_themes[theme])
        settings.update({"color_theme": appearance_themes[theme]})
        self.save_user_settings()

    def change_currency_symbol(self, symbol):
        settings.update({"currency_symbol": symbol})
        self.save_user_settings()

    def load_user_settings(self):
        global settings
        try:
            with open("user_settings.json", "r") as f:
                settings = json.load(f)
                # Apply settings to the app
                if "appearance_mode" in settings:
                    ctk.set_appearance_mode(settings["appearance_mode"])
                else:
                    ctk.set_appearance_mode("system")  # Default to system mode if not specified
                    settings["appearance_mode"] = "system"
                if "color_theme" in settings:
                    ctk.set_default_color_theme(settings["color_theme"])
                else:
                    ctk.set_default_color_theme("blue")  # Default to blue theme if not specified
                    settings["color_theme"] = "blue"
                if "currency_symbol" not in settings:
                    settings["currency_symbol"] = "$"  # Default to USD if not specified
            self.save_user_settings()  # Save settings to ensure defaults are written if they were missing
        except FileNotFoundError:
            # If the file doesn't exist, create it with default settings
            default_settings = {
                "appearance_mode": "system",
                "color_theme": "blue",
                "currency_symbol": "$"
            }
            settings = default_settings
            self.save_user_settings()

    def save_user_settings(self):
        with open("user_settings.json", "w") as f:
            json.dump(settings, f, indent=4, sort_keys=True)

    def format_currency(self, amount):
        symbol = settings["currency_symbol"]
        return f"{symbol} {amount:,.2f}"


app = App()
app.mainloop()