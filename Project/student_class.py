
class StudentClass:
    def __init__(self, name, credits):
        self.name = name
        self.credits = credits
        self.grades = []

    def add_grade(self, grade, name="Assignment", weight=1.0):
        self.grades.append({
            "name": name,
            "grade": grade,
            "weight": weight
        })

    def display_info(self):
        print(self.name, "-", self.credits, "credits")

    def display_grades(self):
        print("Grades for", self.name)

        if len(self.grades) == 0:
            print("No grades entered yet.")
        else:
            for item in self.grades:
                if isinstance(item, dict):
                    print(item["name"], "-", item["grade"])
                else:
                    print("Grade:", item)

    def calculate_average(self):
        if len(self.grades) == 0:
            return None

        total = 0
        total_weight = 0

        for item in self.grades:
            if isinstance(item, dict):
                total += item["grade"] * item["weight"]
                total_weight += item["weight"]
            else:
                total += item
                total_weight += 1

        if total_weight == 0:
            return None

        return total / total_weight

    def delete_grade(self, index):
        if 0 <= index < len(self.grades):
            self.grades.pop(index)
            return True
        return False


    def edit_grade(self, index, new_grade, new_name=None, new_weight=None):
        if not 0 <= index < len(self.grades):
            return False

        if not 0 <= new_grade <= 100:
            return False

        item = self.grades[index]

        if isinstance(item, dict):
            name = item["name"]
            weight = item["weight"]
        else:
            name = f"Assignment {index + 1}"
            weight = 1.0

        if new_name is not None:
            name = new_name.strip()

        if new_weight is not None:
            weight = new_weight

        if not name or not 0 < weight <= 100:
            return False

        total_weight = 0

        for i, other in enumerate(self.grades):
            if i != index:
                if isinstance(other, dict):
                    total_weight += other["weight"]
                else:
                    total_weight += 1.0

        if total_weight + weight > 100.00000001:
            return False

        self.grades[index] = {
            "name": name,
            "grade": new_grade,
            "weight": weight
        }

        return True
