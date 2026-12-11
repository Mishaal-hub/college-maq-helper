college="Harvard"
year=3
print(f"I am a {year}rd year student at {college}.")
attendance=78
if(attendance>=75):
    print("You are eligible to write the exams.")
else:
    print("Attendance is low so you are not eligible to write the exams.")
topics=["Library","Exam","Bus Pass"]
for topic in topics:
    print(f"Students ask about - {topic}")