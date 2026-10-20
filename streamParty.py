import math
import customtkinter as ctk # https://customtkinter.tomschimansky.com/documentation/
import json # https://docs.python.org/3/library/json.html
import CTkMenuBar 

# Create top bar menu
## Conversions menu for bits, subs, other? to $ (support multiple currencies) - save to user_settings.json
## Allow for saving of recurring goals and milestones
## Create window for creating new goals and milestones
# Main window for displaying goals and milestones
## Sliders/numeric values for progress tracking - easy to update
# Support dark mode and light mode - save to user_settings.json
# Possibly build an installer instead of converting to exe with pyinstaller

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Stream Party")
        self.geometry("1200x800")
        self.minsize(800, 600)
        self.resizable(True, True)

        menu = CTkMenuBar.CTkMenuBar(self)
        menu.add_cascade("Menu")

app = App()
app.mainloop()