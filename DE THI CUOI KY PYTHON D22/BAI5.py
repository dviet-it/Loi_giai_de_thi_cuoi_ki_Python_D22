class Student:
    def __init__(self, st_first_name, st_last_name, st_gender, st_birth_day, class_code, st_id, st_gpa):
        self.st_first_name = st_first_name
        self.st_last_name = st_last_name
        self.st_gender = st_gender
        self.st_birth_day = st_birth_day
        self.class_code = class_code
        self.st_id = st_id
        self.st_gpa = st_gpa

    def get_st_gpa(self):
        return self.st_gpa
    
def filter_student_by_gpa(students, t_gpa):
    lst_student_by_gpa = []

    for st in students:
        if st.get_st_gpa() >= t_gpa:
            lst_student_by_gpa.append(st)

    lst_student_by_gpa.sort(key = lambda x: x.st_first_name)

    return lst_student_by_gpa
