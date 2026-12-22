##Applied AI
study_hours = float(input("Enter daily study hours:"))
if study_hours >= 5:
    print("AI Prediction: Student may get Good Marks")
elif study_hours >=3:
    print("AI Prediction: Student may get Average Marks")
else:
    print("AI Prediction: Student may need More Practice")

#Applied AI-User Defined Example
name = input("Enter student name:")
study_hours = float(input("Enter daily hours:"))
attendance = float(input("Enter attendance percentage:"))
print("\nStudent performance Prediction")
if study_hours >= 5 and attendance >=75:
    print(name,"may achieve Excellent Performance")
elif study_hours >=3 and attendance >= 60:
    print(name,"may achieve Average Performance")
else:
    print(name,"needs more study and attendance")
