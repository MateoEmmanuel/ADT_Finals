#!/usr/bin/env python3
print("====== Enrollment System ======")

fullname = input("Enter your Fullname: ")
address = input("Enter your Address: ")
age = input("Enter your Age: ")

print("\nAvailable Courses: ")
courses = ["BSIT", "BSCS", "BSCE"]
for cn, c in enumerate(courses, 1):
	print(f"{c}")

course_choice = int(input("Enter your course [1-3]: "))
course_selected = courses[course_choice - 1]

print(f"You have chosen the course: {course_selected}") 


print("\nAvailable Subjects: ")
subjects = ["PE", "Science", "Coding", "Designing", "Software", "Hardware", "English", "History", "Pag-papakatao"]
for sn, s in enumerate(subjects, 1):
	print(f"{s}")

rate = 5000
chosen_subjects = []

while True:
	subject_choices =  input("Enter your subjects to be enrolled [separate them using comma]: ")
	
	try:
		index = [int(sn.strip()) - 1 for sn in subject_choices.split(",")] 

		if all(0 <= sn <len(subjects) for sn in index):
			chosen_subjects = [subjects[sn] for sn in index]
			break
		else:
			print("Invalid Subject Number Entered!!! \n ----Try Again----")
	except ValueError:
		print("Invalid input, only use number and comma!!! \n ----Try Again----")

total_payment = len(chosen_subjects) * rate

print("Your Choosen Subjects are: ")
for subj in chosen_subjects:
	print(f"-> {subj}")

print(f"Your Total Payment is: {total_payment}")

print("\n\nFinalizing...")

print("\n\n------receipt------")
print(f"Fullname: {fullname}")
print(f"Address: {address}")
print(f"Age: {age}")
print(f"Course Selected: {course_selected}")
print("Subject/s Selected: ")
for subj in chosen_subjects:
        print(f"-> {subj}")
print("-------------------")
print(f"Total Payment/Balance: {total_payment}")
print("-------------------")
