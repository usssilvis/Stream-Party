# StreamParty

## Table of Contents
- [Description](#description)
    - [Video Demo](#video-demo)
- [Main Window](#main-window)
    - [Total Value of Donations](#total-value-of-donations)
    - [Goal and Milestone Progress](#goal-and-milestone-progress)
- [Menu Options](#menu-options)
    - [File Menu](#file-menu)
    - [Settings Menu](#settings-menu)
    - [Goal Editor](#goal-editor)
    - [Milestone Editor](#milestone-editor)
    - [Calculate Total](#calculate-total)
    - [Help](#help)
- [Editing Goals and Milestones](#editing-goals-and-milestones)
    - [Goal Editor Window](#goal-editor-window)
    - [Milestone Editor Window](#milestone-editor-window)
- [Keyboard Shortcuts](#keyboard-shortcuts)

## Description

StreamParty is an app to build and track recurring goals and milestones based on monetary donations from a Twitch stream (in the form of bits, subscriptions, and direct donations). It was inspired by a House Party event that a streamer friend of mine hosts every year, where they have recurring goals with actions associated and increasing milestones. 

Goals are considered "recurring" - they are designed with the expectation that the goal will be met multiple times. For example, if a goal name was "Drink a Coffee" and it had a value of $100, the expectation would be that for every $100 donated (either through bits, subs, or direct donations), the streamer or another on the stream would drink a coffee. 

Milestones are one-time events. Typically milestones values are larger than goal values, and milestone actions are expected to happen once during the stream. 

Included with streamParty.py is a python library helper.py that I wrote to manage the data structure for goals and milestones. The data structure is arranged such that it is a list of lists of dicts, where the first list is a list of goals and the second list is a list of milestones. Another dictionary is included after the lists to store the number of bits and subs and the values of bits, subs, donations, and the total value. Key data about each is created, updated, and saved via this library. 

streamParty.py is built using customtkinter as the UI framework. 

streamParty.py uses the following Python libraries not included in the standard installation:

- CTkMenuBar
- customtkinter
- genson
- jsonschema
- markdown
- tkinterweb

Special thanks to C. White for the design of the Stream Party icon.

### Video Demo

https://www.youtube.com/watch?v=zP6QGfFxsbo

## Main Window

![Sample File](Sample_File.png)

### Total Value of Donations

The total value of donations is calculated using inputs from the user for the number of bits, subs, and total donations given. The total value is calculated using the conversion values for bits and subs to currency in the [Settings Menu](#settings-menu) and is shown on the screen using the [Calculate Total](#calculate-total) function. 

### Goal and Milestone Progress

Goal and milestone progress are displayed on the bottom-left and bottom-right sides of the screen, respectively. 

In the Goals Progress window, the following fields are displayed for each goal:

- Name
    - The name of the goal, as entered in the [Goal Editor Window](#goal-editor-window).
- Value
    - The value of the goal, as entered in the [Goal Editor Window](#goal-editor-window).
- Reached Number
    - How many times the goal has been reached (total value divided by goal value, rounded down). This field is filled by running the [Calculate Total](#calculate-total) function.
- Complete Number
    - How many times the goal has been completed. This field is user entered.
- Remaining Number
    - How many more times the goal must be completed to hit the Reached Number. This field is calculated by subtracting the Complete Number from the Reached Number, and will show an invalid indication the Complete Number is greater than the Reached Number. This field is filled by running the [Calculate Total](#calculate-total) function.

In the Milestone Progress window, the following are shown for each milestone:

- Name
    - The name of the milestone, as entered in the [Milestone Editor Window](#milestone-editor-window).
- Value
    - The value of the milestone, as entered in the [Milestone Editor Window](#milestone-editor-window).
    - If the milestone has been reached, the color of the value text will become green.
- Progress Bar
    - A visual indication of the progress towards the milestone. 

## Menu Options

### File Menu

The File menu dropdown allows a user to open or save a set of goals and milestones, as well as any progress that is logged towards those goals and milestones via the entries at the top of the UI for bits, subscriptions, and donations. The file type for these files is .json. 

The File menu can also be used to load a Sample File, which displays a sample set of monetary inputs, goals, and milestones to demonstrate how the program works. 

### Settings Menu

The Settings menu dropdown allows a user to change the settings for the app appearance and currency preferences. The settings are automatically saved to a user_settings.json and automatically read in as the program starts. If user_settings.json does not exist in the local folder that the app is running in, it will create the file. 

The settings that can be changed via the Settings Menu are:

- Appearance Mode
    - Light Mode or Dark Mode
    - Default setting is system (automatic detection of light or dark mode)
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

### Goal Editor

The Goal Editor button opens up the Goal Editor window. For more details, see the [Goal Editor Window](#goal-editor-window) section.

### Milestone Editor

The Milestone Editor button opens up the Milestone Editor window. For more details, see the [Milestone Editor Window](#milestone-editor-window) section.

### Calculate Total

The Calculate Total button uses the entries for bits, subs, and donations on the main window and the currency symbol and conversion settings to calculate the total value of the bits, subs, and donations and display it on the main window. The total value can also be calculated by pressing Enter on any of the fields. The button/Enter will do nothing if any of the entries are empty.

### Help 

The Help button opens this file as an HTML page in a new window. 

## Editing Goals and Milestones

### Goal Editor Window

![Goal Editor](Goal_Editor.png)

The Goal Editor Window allows for adding, deleting, and editing goals. Buttons at the top of the window are used to add goals, select a goal to be deleted, delete the goal, and save the total list of goals. The table in the window is used to edit the names and values of the goals. 

A minimum of 0 goals and a maximum of 10 goals can be used in the program. 

Adding, deleting, and saving goals can also be done via keyboard shortcuts. For more information, see the [Keyboard Shortcuts](#keyboard-shortcuts) section.

### Milestone Editor Window

![Milestone Editor](Milestone_Editor.png)

The Milestone Editor Window allows for adding, deleting, and editing milestones. Buttons at the top of the window are used to add milestones, select a milestone to be deleted, delete the milestone, and save the total list of milestone. The table in the window is used to edit the names and values of the milestones. 

A minimum of 0 milestones and a maximum of 10 milestones can be used in the program. 

Adding, deleting, and saving milestones can also be done via keyboard shortcuts. For more information, see the [Keyboard Shortcuts](#keyboard-shortcuts) section.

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
| Select Next Entry | Windows With Entries | Tab | Tab |
| Select Previous Entry | Windows With Entries | Shift + Tab | Shift + Tab |
| Select Yes | Windows With Yes Button | y | y| 
| Select No | Windows With No Button | n | n |

*# is any single digit from 1 to 0, where # is the ID to delete (0 = 10)


