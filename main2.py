from pyscript import document, display

def general_weighted_average(event=None):
    """
    Calculates the General Weighted Average (GWA)
    based on subject grades and displays the result.
    """

    #get the student's first and last name from the input fields
    first_name = document.getElementById('Fname').value
    last_name = document.getElementById('Lname').value

    science = float(document.getElementById('science').value)
    math = float(document.getElementById('math').value)
    english = float(document.getElementById('english').value)           #gets the values from the input fields and converts them to floats
    filipino = float(document.getElementById('filipino').value)
    ict = float(document.getElementById('ict').value)
    pe = float(document.getElementById('pe').value)

    weighted_sum = (
        science * 5 +
        math * 5 +          #this part calculates the weighted sum of subjecs, and each subject is multiplied by its respective unit value
        english * 5 +
        filipino * 3 +
        ict * 2 +
        pe * 1
    )

    total_units = 21 #total number of units
    gwa = weighted_sum / total_units  #gets the GWA

    display(f"Name: {first_name} {last_name}", target="student_info") #first display for the student's name in the HTML element with id "student_info"
    display(f"Your General Weighted Average is {gwa:.2f}", target="output") #second display for the GWA in the HTML element with id "output"
