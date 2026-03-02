import tkinter as tk
tasks=[]#for storing tasks
def add_task(task_text):
    tasks.append({
        "task": task_text,
        "completed": False
    })#store task text,initiallly not completed
    return "task added"
def show_tasks():#display all tasks
    if not tasks:
        return "no tasks"
    result=""#for storing formatted task output

    for i,task in enumerate(tasks):#enumarate gives index and values together
        status="✓" if task["completed"] else "✗"#check if task is completed
        result+=f"{i+1}. {task['task']} [{status}]\n"#format task number text and status
    return result
def agent_brain(ui):
    ui=ui.lower()#convert user input to lowercase for easier processing
    if ui.startswith("add "):#if user wants to add a task
        task_text=ui.replace("add","").strip()#remove add from text
        return add_task(task_text)#call add_task tool
    elif ui=="show":
        return show_tasks()#if useer wants to see task
    else:
        return "Command not recognized. Try 'add <task>' or 'show'."#if command is unknown
def handle_input():
    # Get user input from text box
    user_text = entry.get()
    
    # Send input to agent brain
    response = agent_brain(user_text)
    
    # Display output
    output_label.config(text=response)
    
    # Clear input box
    entry.delete(0, tk.END)
window = tk.Tk()
window.title("Simple Agentic Task Manager")
window.geometry("400x350")


title_label = tk.Label(window, text="Agentic Task Manager", font=("Arial", 14))
title_label.pack(pady=10)


entry = tk.Entry(window, width=40)
entry.pack(pady=5)


submit_button = tk.Button(window, text="Submit", command=handle_input)
submit_button.pack(pady=5)


output_label = tk.Label(window, text="", justify="left")
output_label.pack(pady=10)

window.mainloop()