def student_analysis():
    students ={"Ali" : 85,
               "Sara" : 92,
               "John" : 70}
    highest=max(students, key=students.get)
    lowest=min(students, key=students.get)
    average=sum(students.values()) / len(students)

    print("highest : ",highest, "-" , students[highest])
    print("lowest : ",lowest, "-" , students[lowest])
    print("average : ",average)


student_analysis()
