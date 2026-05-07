from pyscript import display, document
import matplotlib.pyplot as plt
import numpy as np
import logging
logging.getLogger('matplotlib').setLevel(logging.ERROR)

days_list = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
absences_dict = {day: 0 for day in days_list}

def handle_submit(event):
    event.preventDefault()

    selected_day = document.getElementById("day").value
    new_absences = document.getElementById("absences").value
    
    if not new_absences:
        return
        
    absences_dict[selected_day] = int(new_absences)
    
    # Target the specific container in HTML
    container = document.getElementById("graph-container")
    if container:
        container.innerHTML = "" # Clear old graph

    # Change size of the graph and set how high the graph goes
    fig, ax = plt.subplots(figsize=(8, 5))
    y_values = [absences_dict[d] for d in days_list]
    
    #Shows how the graph works, designs it
    ax.plot(days_list, y_values, marker='o', linestyle='-', color='#db2777', linewidth=2)
    ax.set_title("Weekly Attendance (Absences)")
    ax.set_ylabel("Absences")
    ax.set_ylim(bottom=0)
    ax.grid(True, alpha=0.3)
    
    # Display directly into the container
    display(fig, target="graph-container")

document.getElementById("attendanceForm").onsubmit = handle_submit