from pyscript import document, display

# Dictionary storing school club information
clubs_sec = {
    "Social Science Club": {
        "Description": "A club for students who enjoy Social Sciences", 
        "Meeting Time": "Every Tuesday and Thursday at 3 PM",
        "Location": "Room 410",
        "Advisor": "Mr. Lim",
        "Number of Members": "25",
        "Category": "Academic Club"
    },
    "Science Club": {
        "Description": "A club for students who enjoy Science activities",
        "Meeting Time": "Every Tuesday and Friday at 3 PM",
        "Location": "Room 406",
        "Advisor": "Ms. Maramag",
        "Number of Members": "25",
        "Category": "Academic Club"
    },
    "Communication Arts Club": {
        "Description": "For students interested in communication and arts",
        "Meeting Time": "Wednesday & Friday, 3 PM",
        "Location": "Room 404",
        "Advisor": "Ms. Yannis",
        "Number of Members": "25",
        "Category": "Academic Club"
    },
    "Math Club": {
        "Description": "For students who love math and problem-solving",
        "Meeting Time": "Monday, 2–4 PM",
        "Location": "Room 310",
        "Advisor": "Mr. Gabuya",
        "Number of Members": "25",
        "Category": "Academic Club"
    },
    "Volleyball Club": {
        "Description": "Students who enjoy playing volleyball",
        "Meeting Time": "Wednesday, 3–5 PM",
        "Location": "Quadrangle",
        "Advisor": "Mr. Ruiz",
        "Number of Members": "25",
        "Category": "Non-Academic Club"
    },
    "Basketball Club": {
        "Description": "Students who enjoy playing basketball",
        "Meeting Time": "Tuesday & Thursday, 3 PM",
        "Location": "Quadrangle",
        "Advisor": "Mr. Ruiz",
        "Number of Members": "25",
        "Category": "Non-Academic Club"
    }
}

def show_description(e): #defining the function
    """
    Display the selected club's information in the summary div
    """
    print("Function called!")  #debugging print statement added this line after multiple attempts to fix the issue pls check docs file for my reference and how I tried to figure out how to use this pls
    selected_club = document.getElementById("clubs_sec").value

    if not selected_club: #just in case, if no club is selected this will show and prevent errors/stop the function from proceeding
        display("Please select a club.", target="summary", append=False)
        return #Exit the function if no club is selected

    club = clubs_sec[selected_club] #retrieve the club info from the dictionary

    summary = f""" 
    | {selected_club} |
    |Description: {club['Description']}|
    |Meeting Time:{club['Meeting Time']}|
    |Location: {club['Location']}|        
    |Advisor:{club['Advisor']}|
    |Members:{club['Number of Members']}|
    |Category:{club['Category']}|
    """
        #created a formatted string to display the club information

    display(summary, target="summary", append=False) #display the summary in the div with id "summary", append=False to replace previous content