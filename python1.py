from tkinter import *
from tkinter import messagebox

def calculate():
    try:
        m1 = int(txt1.get())
        m2 = int(txt2.get())
        m3 = int(txt3.get())

        total = m1 + m2 + m3
        average = total / 3

        if average >= 75:
            grade = "A"
        elif average >= 60:
            grade = "B"
        elif average >= 50:
            grade = "C"
        elif average >= 40:
            grade = "D"
        else:
            grade = "Fail"

        lbl_total.config(text="Total Marks : " + str(total))
        lbl_avg.config(text="Average Marks : " + format(average, ".2f"))
        lbl_grade.config(text="Grade : " + grade)

    except ValueError:
        messagebox.showerror("Error", "Please enter valid marks")

# Create main window
root = Tk()
root.title("Student Grade Calculator")
root.geometry("400x350")

# Heading
Label(root, text="Student Grade Calculator", font=("Arial", 16, "bold")).pack(pady=10)

# Subject 1
Label(root, text="Subject 1 Marks").pack()
txt1 = Entry(root)
txt1.pack()

# Subject 2
Label(root, text="Subject 2 Marks").pack()
txt2 = Entry(root)
txt2.pack()

# Subject 3
Label(root, text="Subject 3 Marks").pack()
txt3 = Entry(root)
txt3.pack()

# Calculate Button
Button(root, text="Calculate", command=calculate).pack(pady=15)

# Result Labels
lbl_total = Label(root, text="Total Marks : ")
lbl_total.pack()

lbl_avg = Label(root, text="Average Marks : ")
lbl_avg.pack()

lbl_grade = Label(root, text="Grade : ")
lbl_grade.pack()

# Run application
root.mainloop()