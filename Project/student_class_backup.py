
class StudentClass:
    def __init__(self, name, credits):
        self.name = name
        self.credits = credits
        self.grades = []

    def add_grade(self, grade):
        self.grades.append(grade)

    def display_info(self):
        print(self.name, "-", self.credits, "credits")

    def display_grades(self):
        print("Grades for", self.name)

        if len(self.grades) == 0:
            print("No grades entered yet.")
        else:
            for grade in self.grades:
                print("Grade:", grade)

    def calculate_average(self):
        if len(self.grades) == 0:
            return None
        else:
            total = sum(self.grades)
            average = total / len(self.grades)
            return average

    def delete_grade(self, index):
        if 0 <= index < len(self.grades):
            self.grades.pop(index)
            return True
        return False

    def edit_grade(self, index, new_grade):
        if 0 <= index < len(self.grades):
            if 0 <= new_grade <= 100:
                self.grades[index] = new_grade
                return True
        return False