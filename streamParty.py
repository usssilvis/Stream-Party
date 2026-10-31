import CTkMenuBar # https://pypi.org/project/CTkMenuBar/
import customtkinter as ctk # https://customtkinter.tomschimansky.com/documentation/
import darkdetect
from helper import *
import json # https://docs.python.org/3/library/json.html
import markdown # https://pypi.org/project/Markdown/
from pathlib import Path
from tkinterweb import HtmlFrame # https://tkinterweb.readthedocs.io/en/latest/

# Create top bar menu
## Possibly perform validation on bits and subs to currency inputs instead of generating a error popup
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

class EditorWindow(ctk.CTkToplevel):
    def __init__(self, title):
        super().__init__()
        self.title(title)
        self.geometry("800x600")
        self.resizable(False, False)
        self.transient(self.master)  # Set the parent window
        self.grab_set()  # Make the window modal


button_values = {
    "Light Mode": "light",
    "Dark Mode": "dark",
    "Blue": "blue",
    "Green": "green",
    "Dark Blue": "dark-blue"
}

colors = {
    "dark": "#242424",
    "light": "#ebebeb",
}

class App(ctk.CTk):
    def __init__(self):
        self.load_user_settings()
        
        super().__init__()
        self.title("Stream Party")
        self.geometry("1200x800")
        self.minsize(800, 600)
        self.resizable(True, True)

        # self.full_list = form_list(goal_num=2, milestone_num=2)  # Initialize with 2 goals and 2 milestones
        self.full_list = None

        try:
            self.full_list = open_goals_and_milestones(settings["last_opened_file"])
        except:
            self.full_list = None

        menu_bar = CTkMenuBar.CTkMenuBar(self)

        # Create the File menu - save and open goals and milestones
        file_button = menu_bar.add_cascade("File")
        file_dropdown = CTkMenuBar.CustomDropdownMenu(widget=file_button)
        file_dropdown.add_option("New File", command=self.new_file)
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

        # Create a Goal Editor button - allows for editing of the goals
        goal_editor_button = menu_bar.add_cascade("Goal Editor", command=self.goal_editor)

        # Create a Calculate Total button - calculates the total value of bits, subs, and donations given inputs and settings
        calculate_button = menu_bar.add_cascade("Calculate Total", command=self.calculate_total)

        # Register a method to be used as a validation command
        self.validate_cmd = (self.register(self.validate_numeric), "%S")

        # Primary Frames
        self.tracking_frame = ctk.CTkFrame(self, fg_color=(colors["light"], colors["dark"]))
        self.tracking_frame.place(relwidth=1, relheight=0.2, relx=0, rely=0, y=25)
        self.goals_frame = ctk.CTkFrame(self, fg_color=(colors["light"], colors["dark"]))
        self.goals_frame.place(relwidth=0.5, relheight=0.77, relx=0, rely=0.2, y=25)
        self.milestones_frame = ctk.CTkFrame(self, fg_color=(colors["light"], colors["dark"]))
        self.milestones_frame.place(relwidth=0.5, relheight=0.77, relx=0.5, rely=0.2, y=25)

        # Secondary Frames for tracking_frame
        self.bits_label_frame = ctk.CTkFrame(self.tracking_frame, fg_color=(colors["light"], colors["dark"]))
        self.bits_label_frame.place(relwidth=0.25, relheight=0.5, relx=0, rely=0)
        self.bits_label = ctk.CTkLabel(self.bits_label_frame, text="Bits Total", font=("", 18))
        self.bits_label.pack(fill="both", expand=True)

        self.bits_entry_frame = ctk.CTkFrame(self.tracking_frame, fg_color=(colors["light"], colors["dark"]))
        self.bits_entry_frame.place(relwidth=0.25, relheight=0.5, relx=0, rely=0.5)
        self.bits_entry = ctk.CTkEntry(self.bits_entry_frame, takefocus=True, font=("", 18), justify="center", validate="key", validatecommand=self.validate_cmd)
        self.bits_entry.bind("<Return>", self.calculate_total)
        self.bits_entry.pack(fill="both", expand=True, padx=10, pady=10)

        self.subs_label_frame = ctk.CTkFrame(self.tracking_frame, fg_color=(colors["light"], colors["dark"]))
        self.subs_label_frame.place(relwidth=0.25, relheight=0.5, relx=0.25, rely=0)
        self.subs_label = ctk.CTkLabel(self.subs_label_frame, text="Subs Total", font=("", 18))
        self.subs_label.pack(fill="both", expand=True)

        self.subs_entry_frame = ctk.CTkFrame(self.tracking_frame, fg_color=(colors["light"], colors["dark"]))
        self.subs_entry_frame.place(relwidth=0.25, relheight=0.5, relx=0.25, rely=0.5)
        self.subs_entry = ctk.CTkEntry(self.subs_entry_frame, takefocus=True, font=("", 18), justify="center", validate="key", validatecommand=self.validate_cmd)
        self.subs_entry.bind("<Return>", self.calculate_total)
        self.subs_entry.pack(fill="both", expand=True, padx=10, pady=10)

        self.donation_label_frame = ctk.CTkFrame(self.tracking_frame, fg_color=(colors["light"], colors["dark"]))
        self.donation_label_frame.place(relwidth=0.25, relheight=0.5, relx=0.5, rely=0)
        self.donation_label = ctk.CTkLabel(self.donation_label_frame, text="Donations Total", font=("", 18))
        self.donation_label.pack(fill="both", expand=True)

        self.donation_entry_frame = ctk.CTkFrame(self.tracking_frame, fg_color=(colors["light"], colors["dark"]))
        self.donation_entry_frame.place(relwidth=0.25, relheight=0.5, relx=0.5, rely=0.5)
        self.donation_entry = ctk.CTkEntry(self.donation_entry_frame, takefocus=True, font=("", 18), justify="center", validate="key", validatecommand=self.validate_cmd)
        self.donation_entry.bind("<Return>", self.calculate_total)
        self.donation_entry.pack(fill="both", expand=True, padx=10, pady=10)

        self.total_label_frame = ctk.CTkFrame(self.tracking_frame, fg_color=(colors["light"], colors["dark"]))
        self.total_label_frame.place(relwidth=0.25, relheight=0.5, relx=0.75, rely=0)
        self.total_label = ctk.CTkLabel(self.total_label_frame, text="Total Value", font=("", 18))
        self.total_label.pack(fill="both", expand=True)

        self.total_value_frame = ctk.CTkFrame(self.tracking_frame, fg_color=(colors["light"], colors["dark"]))
        self.total_value_frame.place(relwidth=0.25, relheight=0.5, relx=0.75, rely=0.5)
        self.total_value = ctk.CTkLabel(self.total_value_frame, text="", font=("", 18))
        self.total_value.pack(fill="both", expand=True)
        
    def goal_editor(self):
        self.goal_editor_window = EditorWindow(title="Goal Editor")
        self.goal_button_frame = ctk.CTkFrame(self.goal_editor_window, fg_color=(colors["light"], colors["dark"]))
        self.goal_button_frame.place(relwidth=1, relheight=0.15, relx=0, rely=0)

        self.add_goal_button_frame = ctk.CTkFrame(self.goal_button_frame, fg_color=(colors["light"], colors["dark"]))
        self.add_goal_button_frame.place(relwidth=0.2, relheight=1, relx=0.1, rely=0)
        self.add_goal_button = ctk.CTkButton(self.add_goal_button_frame, text="Add Goal", command=self.add_goal)
        self.add_goal_button.pack(fill="both", expand=True, padx=20, pady=20)

        self.goal_delete_option_frame = ctk.CTkFrame(self.goal_button_frame, fg_color=(colors["light"], colors["dark"]))
        self.goal_delete_option_frame.place(relwidth=0.2, relheight=1, relx=0.3, rely=0)
        self.goal_delete_option_menu = ctk.CTkOptionMenu(self.goal_delete_option_frame, state="disabled", values=["ID"], anchor="center")
        self.goal_delete_option_menu.pack(fill="both", expand=True, padx=20, pady=20)

        self.del_goal_button_frame = ctk.CTkFrame(self.goal_button_frame, fg_color=(colors["light"], colors["dark"]))
        self.del_goal_button_frame.place(relwidth=0.2, relheight=1, relx=0.5, rely=0)
        self.del_goal_button = ctk.CTkButton(self.del_goal_button_frame, text="Delete Goal", command=self.delete_goal)
        self.del_goal_button.pack(fill="both", expand=True, padx=20, pady=20)

        self.save_goal_button_frame = ctk.CTkFrame(self.goal_button_frame, fg_color=(colors["light"], colors["dark"]))
        self.save_goal_button_frame.place(relwidth=0.2, relheight=1, relx=0.7, rely=0)
        self.save_goal_button = ctk.CTkButton(self.save_goal_button_frame, text="Save Goals", command=self.save_goals)
        self.save_goal_button.pack(fill="both", expand=True, padx=20, pady=20)

        self.goal_entry_frame = ctk.CTkFrame(self.goal_editor_window, fg_color=(colors["light"], colors["dark"]))
        self.goal_entry_frame.place(relwidth=1, relheight=0.85, relx=0, rely=0.15)

        not_editable_row = 0
        not_editable_column = 0
        header_row = ["ID", "Name", f"Value ({settings["currency_symbol"]})"]
        self.col_widths = [50, 620, 100]
        self.goal_entries = []
        self.goal_ids = ["ID"]

        if self.full_list is None:
            row_values = []
            for c_idx in range(3):
                entry = ctk.CTkEntry(self.goal_entry_frame, justify="center", width=self.col_widths[c_idx], takefocus=False)
                entry.insert(0, header_row[c_idx])
                entry.grid(row=0, column=c_idx, padx=5, pady=5)
                entry.configure(state="disabled")
                row_values.append(entry)
            self.goal_entries.append(row_values)
        else:
            for r_idx in range(len(self.full_list[0])+1):
                row_values = []
                for c_idx in range(3):
                    is_editable = r_idx != not_editable_row and c_idx != not_editable_column
                    entry = ctk.CTkEntry(self.goal_entry_frame, justify="center", width=self.col_widths[c_idx])
                    if r_idx == not_editable_row:
                        entry.insert(0, header_row[c_idx])
                    else:
                        if c_idx == not_editable_column:
                            entry.insert(0, str(self.full_list[0][r_idx-1]["goal_id"]))
                            self.goal_ids.append(str(self.full_list[0][r_idx-1]["goal_id"]))
                        elif c_idx == 1:
                            entry.insert(0, self.full_list[0][r_idx-1]["goal_name"])
                        elif c_idx == 2:
                            entry.insert(0, self.full_list[0][r_idx-1]["goal_value"])
                    entry.grid(row=r_idx, column=c_idx, padx=5, pady=5)
                    if not is_editable:
                        entry.configure(state="disabled", takefocus=False)
                    else:
                        entry.configure(takefocus=True)
                    if c_idx == 2:
                        entry.configure(validate="key", validatecommand=self.validate_cmd)
                    row_values.append(entry)
                self.goal_entries.append(row_values)
            self.goal_delete_option_menu.configure(state="enabled", values=self.goal_ids)

    def add_goal(self):
        max_id = 0
        for value in self.goal_ids:
            if value == "ID":
                continue
            elif int(value) > max_id:
                max_id = int(value)
        new_id = max_id + 1
        row_values = []
        for c_idx in range(3):
            is_editable = c_idx != 0
            entry = ctk.CTkEntry(self.goal_entry_frame, justify="center", width=self.col_widths[c_idx])
            if c_idx == 0:
                entry.insert(0, str(new_id))
                self.goal_ids.append(str(new_id))
            else:
                entry.insert(0, "")
            entry.grid(row=new_id, column=c_idx, padx=5, pady=5)
            if not is_editable:
                entry.configure(state="disabled", takefocus=False)
            else:
                entry.configure(takefocus=True)
            if c_idx == 2:
                entry.configure(validate="key", validatecommand=self.validate_cmd)
            row_values.append(entry)
        self.goal_entries.append(row_values)
        if new_id == 10:
            self.add_goal_button.configure(state="disabled")
        self.goal_delete_option_menu.configure(state="enabled", values=self.goal_ids)

    def delete_goal(self):
        delete = None

    def save_goals(self):
        first_row = 0
        for id in self.goal_entries:
            if first_row == 0: # First row is header data, skip
                first_row += 1
                continue
            goal_id = id[0].get()
            goal_name = id[1].get()
            goal_value = id[2].get()
            goal_id_found = False
            for goal in self.full_list[0]:
                if goal["goal_id"] == int(goal_id):
                    goal_id_found = True
                    goal_reached_number = goal["goal_reached_number"]
                    goal_action_taken = goal["goal_action_taken"]
            if goal_id_found:
                self.full_list = update_goal_list(self.full_list, int(goal_id), goal_name, goal_value, goal_reached_number, goal_action_taken)
            else:
                self.full_list = add_goal(self.full_list, goal_id, goal_name, goal_value, 0, 0)
    
    def calculate_total(self, event=None):
        if self.bits_entry.get() != "" and self.subs_entry.get() != "" and self.donation_entry.get() != "":
            bits = float(self.bits_entry.get())
            subs = float(self.subs_entry.get())
            donations = float(self.donation_entry.get())
            bits_value = bits * settings["bits_to_currency"] / 100
            subs_value = subs * settings["subs_to_currency"]
            total_value = bits_value + subs_value + donations
            self.total_value.configure(text=self.format_currency(total_value))
    
    def change_mode(self, mode):
        ctk.set_appearance_mode(button_values[mode])
        settings.update({"appearance_mode": button_values[mode]})
        self.save_user_settings()
        try: # Apply new appearance mode setting to the documentation window if it is already open
            if self.docwindow is not None or self.docwindow.winfo_exists():
                if settings.get("appearance_mode") == "dark":
                    dark_mode = True
                elif settings.get("appearance_mode") == "light":
                    dark_mode = False
                self.docframe.configure(dark_theme_enabled=dark_mode)
                self.docframe.load_html(self.html)
        except AttributeError: # handles the error if the self.docwindow hasn't been initialized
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
                if "last_opened_file" not in settings:
                    settings["last_opened_file"] = ""
            self.save_user_settings()  # Save settings to ensure defaults are written if they were missing
        except FileNotFoundError:
            # If the file doesn't exist, create it with default settings
            default_settings = {
                "appearance_mode": "system",
                "color_theme": "blue",
                "currency_symbol": "$",
                "bits_to_currency": 1.0,
                "subs_to_currency": 2.5,
                "directory": str(Path.cwd()),
                "last_opened_file": "",
            }
            settings = default_settings
            self.save_user_settings()

    def save_user_settings(self):
        with open("user_settings.json", "w") as f:
            json.dump(settings, f, indent=4, sort_keys=True)

    def validate_numeric(self, text):
        return text.isdigit()

    def new_file(self):
        self.full_list = None

    def open_file_dialog(self):
        filetypes = ("JSON files", "*.json")
        filepath = Path(settings.get("directory", str(Path.cwd())))
        filename = ctk.filedialog.askopenfilename(title="Open File", initialdir=filepath, filetypes=[filetypes], defaultextension=".json")
        filepath_update = Path(filename).parent
        settings.update({"directory": str(filepath_update)})
        settings.update({"last_opened_file": filename})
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