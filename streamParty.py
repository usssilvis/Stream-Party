import CTkMenuBar # https://pypi.org/project/CTkMenuBar/
import customtkinter as ctk # https://customtkinter.tomschimansky.com/documentation/
import darkdetect
from helper import *
import json # https://docs.python.org/3/library/json.html
import markdown # https://pypi.org/project/Markdown/
from pathlib import Path
from tkinterweb import HtmlFrame # https://tkinterweb.readthedocs.io/en/latest/

# Create top bar menu
## Create popup to warn that the program must be restarted for color theme to take effect
### May need to destroy and recreate the app window to apply the new color theme without restarting the program
## Allow for saving of recurring goals and milestones
### Show indication when list in internal memory is not saved to file
## Create window for creating new goals and milestones
# Main window for displaying goals and milestones
## Sliders/numeric values for progress tracking - easy to update
## Consider a debounce on updates to bits/subs/donations values, or only consider positive deltas, or use a button to force update
## Function to update values should loop through goals and milestones
## Save bits, subs, donations, and other session metadata to the full_list
## If no goals or milestones, display a sample set of goals and milestones to get started
### Perhaps disable (state) entries/buttons/etc. if a sample version is shown
# Possibly build an installer instead of converting to exe with pyinstaller

class MenuDropdown:
    def __init__(self, widget, name, options, method):
        submenu = widget.add_submenu(name)
        for option in options:
            submenu.add_option(option, command=lambda opt=option: method(opt))

class ErrorToplevelWindow(ctk.CTkToplevel):
    def __init__(self, title, text, width=400, height=300):
        super().__init__()
        self.title(title)
        self.geometry(f"{width}x{height}")
        self.resizable(False, False)
        self.transient(self.master)  # Set the parent window
        self.grab_set()  # Make the window modal
        self.label = ctk.CTkLabel(self, text=text, font=ctk.CTkFont(size=18, weight="bold"))
        self.label.pack(pady=120)

class DocToplevelWindow(ctk.CTkToplevel):
    def __init__(self):
        super().__init__()
        self.title("StreamParty Documentation")
        self.geometry("800x600")
        self.minsize(800, 600)
        self.resizable(True, True)


button_values = {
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

        self.full_list = form_list(goal_num=2, milestone_num=2)  # Initialize with 2 goals and 2 milestones

        menu_bar = CTkMenuBar.CTkMenuBar(self)

        # Create the File menu - save and open goals and milestones
        file_button = menu_bar.add_cascade("File")
        file_dropdown = CTkMenuBar.CustomDropdownMenu(widget=file_button)
        file_dropdown.add_option("Open", command=self.open_file_dialog)
        file_dropdown.add_option("Save", command=self.saveas_file_dialog)

        # Create the Settings menu - settings are saved to user_settings.json and applied on app restart
        settings_button = menu_bar.add_cascade("Settings")
        settings_dropdown = CTkMenuBar.CustomDropdownMenu(widget=settings_button)
        mode_submenu = MenuDropdown(widget=settings_dropdown, name="Appearance Mode", options=["Light Mode", "Dark Mode"], method=self.change_mode)
        theme_submenu = MenuDropdown(widget=settings_dropdown, name="Color Theme", options=["Blue", "Green", "Dark Blue"], method=self.change_color_theme)
        currency_submenu = MenuDropdown(widget=settings_dropdown, name="Currency Symbol", options=["$", "€", "£"], method=self.change_currency_symbol)
        settings_dropdown.add_separator()
        self.bits_input = settings_dropdown.add_option(f"Set Bits to {settings['currency_symbol']} Conversion", command=self.set_bits_conversion)
        self.subs_input = settings_dropdown.add_option(f"Set Subscriptions to {settings['currency_symbol']} Conversion", command=self.set_subs_conversion)

        # Create a Help button - opens README.md
        help_button = menu_bar.add_cascade("Help", command=self.open_readme)
        self.docwindow = None

    def change_mode(self, mode):
        ctk.set_appearance_mode(button_values[mode])
        settings.update({"appearance_mode": button_values[mode]})
        self.save_user_settings()
        try:
            if self.docwindow is not None or self.docwindow.winfo_exists():
                if settings.get("appearance_mode") == "dark":
                    dark_mode = True
                elif settings.get("appearance_mode") == "light":
                    dark_mode = False
                else:
                    try: # if appearance_mode = "system"
                        if darkdetect.theme() == "Dark":
                            dark_mode = True
                        else:
                            dark_mode = False
                    except NameError:
                        dark_mode = False
                self.docframe.configure(dark_theme_enabled=dark_mode)
                self.docframe.load_html(self.html)
        except AttributeError:
            return

    def change_color_theme(self, theme):
        settings.update({"color_theme": button_values[theme]})
        self.save_user_settings()

    def change_currency_symbol(self, symbol):
        settings.update({"currency_symbol": symbol})
        self.save_user_settings()
        # Apply the new currency symbol to any place where it has already been used
        self.bits_input.configure(text=f"Set Bits to {settings['currency_symbol']} Conversion")
        self.subs_input.configure(text=f"Set Subscriptions to {settings['currency_symbol']} Conversion")

    def set_bits_conversion(self):
        bits_window = ctk.CTkInputDialog(title=f"Bits to {settings['currency_symbol']} Conversion", text="Enter the value of 100 bits.")
        bits_value = bits_window.get_input()
        if self.valid_input(bits_value):
            settings.update({"bits_to_currency": float(bits_value.strip())})
            self.save_user_settings()
        else:
            error_window = ErrorToplevelWindow(title="Invalid Input", text="Please enter a valid number \nfor the conversion rate.")

    def set_subs_conversion(self):
        subs_window = ctk.CTkInputDialog(title=f"Subscriptions to {settings['currency_symbol']} Conversion", text="Enter the value of 1 subscription.")
        subs_value = subs_window.get_input()
        if self.valid_input(subs_value):
            settings.update({"subs_to_currency": float(subs_value.strip())})
            self.save_user_settings()
        else:
            error_window = ErrorToplevelWindow(title="Invalid Input", text="Please enter a valid number \nfor the conversion rate.")

    def valid_input(self, input_str):
        if input_str is None or input_str.strip() == "":
            return False
        try:
            x = float(input_str.strip())
            if x < 0:
                return False
            return True
        except ValueError:
            return False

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
                if "bits_to_currency" not in settings:
                    settings["bits_to_currency"] = 1.0  # Default conversion rate
                if "subs_to_currency" not in settings:
                    settings["subs_to_currency"] = 2.5  # Default conversion rate
                if "directory" not in settings:
                    settings["directory"] = str(Path.cwd()) 
            self.save_user_settings()  # Save settings to ensure defaults are written if they were missing
        except FileNotFoundError:
            # If the file doesn't exist, create it with default settings
            default_settings = {
                "appearance_mode": "system",
                "color_theme": "blue",
                "currency_symbol": "$",
                "bits_to_currency": 1.0,
                "subs_to_currency": 2.5,
                "directory": str(Path.cwd())
            }
            settings = default_settings
            self.save_user_settings()

    def save_user_settings(self):
        with open("user_settings.json", "w") as f:
            json.dump(settings, f, indent=4, sort_keys=True)

    def open_file_dialog(self):
        filetypes = ("JSON files", "*.json")
        filepath = Path(settings.get("directory", str(Path.cwd())))
        filename = ctk.filedialog.askopenfilename(title="Open File", initialdir=filepath, filetypes=[filetypes], defaultextension=".json")
        filepath_update = Path(filename).parent
        settings.update({"directory": str(filepath_update)})
        self.save_user_settings()
        self.full_list = open_goals_and_milestones(filename)
        return

    def saveas_file_dialog(self):
        filetypes = ("JSON files", "*.json")
        filepath = Path(settings.get("directory", str(Path.cwd())))
        filename = ctk.filedialog.asksaveasfilename(title="Save File", initialdir=filepath, filetypes=[filetypes], defaultextension=".json")
        filepath_update = Path(filename).parent
        settings.update({"directory": str(filepath_update)})
        self.save_user_settings()
        save_goals_and_milestones(self.full_list, filename)
        return

    def open_readme(self):
        if self.docwindow is None or not self.docwindow.winfo_exists():
            if settings.get("appearance_mode") == "dark":
                dark_mode = True
            elif settings.get("appearance_mode") == "light":
                dark_mode = False
            else:
                try: # if appearance_mode = "system"
                    if darkdetect.theme() == "Dark":
                        dark_mode = True
                    else:
                        dark_mode = False
                except NameError:
                    dark_mode = False
            with open("README.md", "r") as f:
                self.readme_raw_text = f.read()
            self.html = markdown.markdown(self.readme_raw_text)
            self.docwindow = DocToplevelWindow()
            self.docframe = HtmlFrame(self.docwindow, dark_theme_enabled=dark_mode)
            self.docframe.load_html(self.html)
            self.docframe.pack(fill="both", expand=True)
            self.docwindow.after(100, self.docwindow.focus)
        else:
            self.docwindow.deiconify()
            self.docwindow.lift()
            self.docwindow.focus()

    def format_currency(self, amount):
        symbol = settings["currency_symbol"]
        return f"{symbol} {amount:,.2f}"


app = App()
app.mainloop()