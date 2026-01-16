Students={}
def Register(Student_id,Name,Age,Grade):
    if Student_id in Students:
        Students[Student_id].update({
            "name":Name,
            "age":Age,
            "grade":Grade
        })
        print(f"Student {Name} updated successfully")
    else:
        Students[Student_id]={}
        Students[Student_id].update({
            "name":Name,
            "age":Age,
            "grade":Grade
        })
        print(f"Student {Name} registered successfully")
    
def display_students():
    for sid, info in Students.items():
        print(f"ID: {sid}\nName: {info["name"]}\n Age: {info["age"]}\n Grade: {info["grade"]}")
Student1= Register("S001", "Alice", 21, "A")
display_students()