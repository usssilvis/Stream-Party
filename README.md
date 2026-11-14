# StreamParty

#### Video Demo :

#### Description

StreamParty is an app to build and track recurring goals and milestones based on monetary donations from a Twitch stream (in the form of bits, subscriptions, and direct donations). It was inspired by a House Party event that a streamer friend of mine hosts every year, where they have recurring goals with actions associated and increasing milestones. 

Included with streamParty.py is a python library helper.py that I wrote to manage the data structure for goals and milestones. The data structure is arranged such that it is a list of lists of dicts, where the first list is a list of goals and the second list is a list of milestones. Key data about each is created, updated, and saved via this library. 

streamParty.py is build using customtkinter as the UI framework. 

## Keyboard Shortcuts

| Function | Window Applicability | Windows/Linux Shortcut | MacOS Shortcut |
| :---: | :---: | :---: | :---: |
| New File | Main Window | Ctrl + n | Cmd + n |
| Open File | Main Window | Ctrl + o | Cmd + o |
| Save File | Main Window | Ctrl + s | Cmd + s |
| Save File As | Main Window | Ctrl + Shift + S | Cmd + Shift + S |
| Help | Main Window | Ctrl + h | Cmd + h |
| Open Goal Editor | Main Window | Ctrl + Shift + G | Cmd + Shift + G |
| Add Goal | Goal Editor | Ctrl + a | Cmd + a |
| Delete Goal | Goal Editor | Ctrl + #* | Cmd + #*|
| Save Goals | Goal Editor | Ctrl + s | Cmd + s |
| Open Milestone Editor | Main Window | Ctrl + Shift + M | Cmd + Shift + M |
| Add Milestone | Milestone Editor | Ctrl + a | Cmd + a |
| Delete Milestone | Milestone Editor | Ctrl + #* | Cmd + #*|
| Save Milestones | Milestone Editor | Ctrl + s | Cmd + s |
| Close Window | Any Window | Esc | Esc |
| Calculate Total | Main Window | Enter | Enter |
| Select Yes | Windows With Yes Button | y | y| 
| Select No | Windows With No Button | n | n |

*# is any single digit from 1 to 0, where # is the ID to delete (0 = 10)

## Menu Options

### File Menu

The File menu dropdown allows a user to open or save a set of goals and milestones, as well as any progress that is logged towards those goals and milestones via the entries at the top of the UI for bits, subscriptions, and donations. The file type for these files is .json. 

### Settings Menu

The Settings menu dropdown allows a user to change the settings for the app appearance and currency preferences. The settings are automatically saved to a user_settings.json and automatically read in as the program starts. If user_settings.json does not exist in the local folder that the app is running in, it will create the file. 

The settings that can be changed via the Settings Menu are:

- Appearance Mode
    - Light Mode or Dark Mode
    - Default setting is system
- Color Theme
    - Blue, Green, or Dark Blue
    - Default setting is blue
- Currency Symbol
    - $ (Dollar), &euro; (Euro), or &pound; (Pound)
    - Default setting is $
- Bits to Currency Value
    - This is the value in the chosen currency of 100 Twitch bits.
    - Default setting is 1
- Subscriptions to Currency Value
    - This is the value in the chosen currency of 1 Twitch subscription. 
    - Default settings is 2.50. 

Other settings are also saved to user_settings.json, but these are the ones that can be changed via the Menu Options.

### Help 

The Help button opens this file as an HTML page in a new window. 

### Calculate Total

The Calculate Total button uses the entries for bits, subs, and donations on the main window and the currency symbol and conversion settings to calculate the total value of the bits, subs, and donations and display it on the main window. The total value can also be calculated by pressing Enter on any of the fields. The button/Enter will do nothing if any of the entries are empty.




