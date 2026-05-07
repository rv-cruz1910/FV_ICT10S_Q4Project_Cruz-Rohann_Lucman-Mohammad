from pyscript import document

class Classmate:
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    def introduce(self):
        return f'<div class="intro-card">Hi! I\'m <b>{self.name}</b> from section <b>{self.section}</b>. My favorite subject is <b>{self.favorite_subject}</b>.</div>'

# 1. Store classmates in a list (Initial 5 classmates)
classmates = [
   Classmate("Michael Balagat", "Sapphire", "ICT" ),
   Classmate("Miko Bernardo", "Sapphire", "PE" ),
   Classmate("Lorenzo Calida", "Sapphire", "ENGLISH" ),
   Classmate("Carriena Caguiron", "Sapphire", "SS" ),
   Classmate("Rohann Cruz", "Sapphire", "MATH" ),
]

# BUTTON 1: Add a new classmate
def add_classmate_py(event):
    name_in = document.querySelector("#name")
    sect_in = document.querySelector("#section")
    subj_in = document.querySelector("#subject")

    if name_in.value and sect_in.value and subj_in.value:
        # Create new object and add to list
        new_student = Classmate(name_in.value, sect_in.value, subj_in.value)
        classmates.append(new_student)
        
        # Clear the inputs so you know it was "sent"
        name_in.value = ""
        sect_in.value = ""
        subj_in.value = ""
        
        # Optional: alert or console message
        print("Classmate added to the list!")
    else:
        print("Please fill in all fields.")

# BUTTON 2: Use loop to display all introductions
def display_all(event):
    output_div = document.querySelector("#output")
    output_div.innerHTML = ""  # Clear display first
    
    for student in classmates:
        output_div.innerHTML += student.introduce()