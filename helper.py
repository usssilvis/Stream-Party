import json

goal_dict_struct = {
    "goal_id": 0,
    "goal_name": "",
    "goal_value": 0,
    "goal_reached_number": 0,
    "goal_action_taken": 0,
}

milestone_dict_struct = {
    "milestone_id": 0,
    "milestone_name": "",
    "milestone_value": 0,
    "milestone_progress": 0.0, 
    "milestone_achieved": False
}

tracking_dict_struct = {
    "bits_donated": 0,
    "bits_value": 0.0,
    "subs_donated": 0,
    "subs_value": 0.0,
    "donations_donated": 0.0,
    "total_value": 0.0
}

def form_list(goal_num=1, milestone_num=1):
    goal_list = []
    milestone_list = []
    for i in range(goal_num):
        goal_dict = goal_dict_struct.copy()
        goal_dict["goal_id"] = i + 1
        goal_list.append(goal_dict)
    for j in range(milestone_num):
        milestone_dict = milestone_dict_struct.copy()
        milestone_dict["milestone_id"] = j + 1
        milestone_list.append(milestone_dict)
    # Goal list is full_list[0], Milestone list is full_list[1]
    full_list = [goal_list, milestone_list]
    full_list.append(tracking_dict_struct.copy())
    return full_list

def add_goal(full_list, new_goal_id, name, value, reached_number, action_taken):
    new_goal = {
        "goal_id": new_goal_id,
        "goal_name": name,
        "goal_value": value,
        "goal_reached_number": reached_number,
        "goal_action_taken": action_taken
    }
    full_list[0].append(new_goal)
    return full_list

def add_milestone(full_list, new_milestone_id, name, value, progress, achieved):
    new_milestone = {
        "milestone_id": new_milestone_id,
        "milestone_name": name,
        "milestone_value": value,
        "milestone_progress": progress,
        "milestone_achieved": achieved
    }
    full_list[1].append(new_milestone)
    return full_list

def update_goal_list(full_list, goal_id, name, value, reached_number, action_taken):
    for goal in full_list[0]:
        if goal["goal_id"] == goal_id:
            goal["goal_name"] = name
            goal["goal_value"] = value
            goal["goal_reached_number"] = reached_number
            goal["goal_action_taken"] = action_taken
            break
    return full_list

def update_milestone_list(full_list, milestone_id, name, value, progress, achieved):
    for milestone in full_list[1]:
        if milestone["milestone_id"] == milestone_id:
            milestone["milestone_name"] = name
            milestone["milestone_value"] = value
            milestone["milestone_progress"] = progress
            milestone["milestone_achieved"] = achieved
            break
    return full_list

def delete_goal(full_list, goal_id):
    full_list[0] = [goal for goal in full_list[0] if goal["goal_id"] != goal_id]
    return full_list

def delete_milestone(full_list, milestone_id):
    full_list[1] = [milestone for milestone in full_list[1] if milestone["milestone_id"] != milestone_id]
    return full_list

def open_goals_and_milestones(filename="goals_and_milestones.json"):
    if not filename:
        return None  # Exit the function if no filename is provided
    try:
        with open(filename, "r") as f:
            full_list = json.load(f)
            return full_list
    except:
        return None  # Return None if the file doesn't exist or can't be opened

def save_goals_and_milestones(full_list, filename="goals_and_milestones.json"):
    if not filename:
        return  # Exit the function if no filename is provided
    with open(filename, "w") as f:
        json.dump(full_list, f, indent=4)