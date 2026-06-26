import tkinter as tk

# Function to generate sentence
def generate():

    name = name_entry.get()
    age = age_entry.get()
    course = course_entry.get()

    sentence = f"{name} is {age} years old and studies {course}."

    output.delete("1.0", tk.END)
    output.insert(tk.END, sentence)

# Create window
window = tk.Tk()
window.title("Natural Language Generator")
window.geometry("500x400")

# Heading
title = tk.Label(window, text="Natural Language Generator", font=("Arial", 16, "bold"))
title.pack(pady=10)

# Name
tk.Label(window, text="Name").pack()
name_entry = tk.Entry(window, width=40)
name_entry.pack()

# Age
tk.Label(window, text="Age").pack()
age_entry = tk.Entry(window, width=40)
age_entry.pack()

# Course
tk.Label(window, text="Course").pack()
course_entry = tk.Entry(window, width=40)
course_entry.pack()

# Generate Button
button = tk.Button(window, text="Generate Sentence", command=generate)
button.pack(pady=10)

# Output Box
output = tk.Text(window, height=5, width=50)
output.pack()

window.mainloop()