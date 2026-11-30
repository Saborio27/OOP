
import streamlit as st
from student_class import StudentClass
from storage import save_data, load_data

st.title("Student Study & Grade Tracker")

st.write("Welcome to our Student Study & Grade Tracker!")


# Store classes during the session
if "classes" not in st.session_state:
    st.session_state.classes = load_data()

# ADD CLASS
st.subheader("Add Class")

class_name = st.text_input("Enter Class Name:")

credits = st.number_input(
    "Enter Credit Hours:",
    min_value=1,
    max_value=6,
    value=3
)

if st.button("Add Class"):
    if class_name.strip() == "":
        st.error("Please enter a class name.")
    else:
        new_class = StudentClass(class_name, credits)
        st.session_state.classes.append(new_class)
        save_data(st.session_state.classes)
        st.success("Class added successfully!")



# VIEW CLASSES
st.subheader("My Classes")

if len(st.session_state.classes) == 0:
    st.write("No classes added yet.")
else:
    for i, student_class in enumerate(st.session_state.classes):
        col1, col2 = st.columns([4, 1])

        with col1:
            st.write(
                f"{student_class.name} - "
                f"{student_class.credits} credits"
            )

        with col2:
            if st.button(
                "Delete Class",
                key=f"delete_class_{i}"
            ):
                st.session_state.classes.pop(i)
                save_data(st.session_state.classes)

                for key in list(st.session_state.keys()):
                    if key in ["enter_class", "view_class", "average_class"] or key.startswith("grade_"):
                        del st.session_state[key]

                st.rerun()



# ENTER GRADES
st.subheader("Enter Grades")

if len(st.session_state.classes) == 0:
    st.warning("Please add a class first.")
else:
    class_names = [
        student_class.name
        for student_class in st.session_state.classes
    ]

    selected_index = st.selectbox(
        "Choose a Class:",
        range(len(class_names)),
        format_func=lambda i: class_names[i],
        key="enter_class"
    )

    grade = st.number_input(
        "Enter Grade:",
        min_value=0.0,
        max_value=100.0,
        value=0.0
    )

    if st.button("Save Grade"):
        st.session_state.classes[selected_index].add_grade(grade)
        save_data(st.session_state.classes)
        st.success("Grade saved successfully!")


# VIEW GRADES
st.subheader("View Grades")

if len(st.session_state.classes) == 0:
    st.warning("No classes available.")
else:
    class_names = [
        student_class.name
        for student_class in st.session_state.classes
    ]

    view_index = st.selectbox(
        "Select a Class to View Grades:",
        range(len(class_names)),
        format_func=lambda i: class_names[i],
        key="view_class"
    )

    view_class = st.session_state.classes[view_index]

    if len(view_class.grades) == 0:
        st.info("No grades entered for this class.")
    else:
        st.write("Grades for", view_class.name)



        for i, grade in enumerate(view_class.grades):
            col1, col2, col3 = st.columns([3, 1, 1])

            with col1:
                new_grade = st.number_input(
                    f"Grade {i + 1}",
                    min_value=0.0,
                    max_value=100.0,
                    value=float(grade),
                    key=f"grade_{view_index}_{i}"
                )

            with col2:
                if st.button(
                    "Update",
                    key=f"edit_{view_index}_{i}"
                ):
                    view_class.edit_grade(i, new_grade)
                    save_data(st.session_state.classes)
                    st.rerun()

            with col3:
                if st.button(
                    "Delete",
                    key=f"delete_{view_index}_{i}"
                ):
                    view_class.delete_grade(i)
                    save_data(st.session_state.classes)
                    st.rerun()




# CLASS AVERAGE
st.subheader("Class Average")

if len(st.session_state.classes) == 0:
    st.warning("No classes available.")
else:
    average_index = st.selectbox(
        "Select a Class to Calculate Average:",
        range(len(st.session_state.classes)),
        format_func=lambda i: st.session_state.classes[i].name,
        key="average_class"
    )

    average_class = st.session_state.classes[average_index]
    average = average_class.calculate_average()

    if average is None:
        st.info("No grades entered for this class.")
    else:
        if average >= 90:
            letter = "A"
        elif average >= 80:
            letter = "B"
        elif average >= 70:
            letter = "C"
        elif average >= 60:
            letter = "D"
        else:
            letter = "F"

        st.metric("Class Average", f"{average:.2f}%")
        st.metric("Letter Grade", letter)


# GPA CALCULATOR
st.subheader("GPA Calculator")

total_points = 0
total_credits = 0

for student_class in st.session_state.classes:
    average = student_class.calculate_average()

    if average is not None:
        if average >= 90:
            points = 4.0
        elif average >= 80:
            points = 3.0
        elif average >= 70:
            points = 2.0
        elif average >= 60:
            points = 1.0
        else:
            points = 0.0

        total_points += points * student_class.credits
        total_credits += student_class.credits

if total_credits > 0:
    gpa = total_points / total_credits

    st.metric("Estimated Semester GPA", f"{gpa:.2f}")
    st.write("Total Graded Credit Hours:", total_credits)
else:
    st.info("Add classes and grades to calculate your GPA.")


# ACADEMIC DASHBOARD
st.subheader("Academic Dashboard")

if len(st.session_state.classes) == 0:
    st.info("No classes available.")
else:
    dashboard_data = []

    for student_class in st.session_state.classes:
        average = student_class.calculate_average()

        if average is None:
            letter = "N/A"
            average_text = "N/A"
        else:
            average_text = f"{average:.2f}%"

            if average >= 90:
                letter = "A"
            elif average >= 80:
                letter = "B"
            elif average >= 70:
                letter = "C"
            elif average >= 60:
                letter = "D"
            else:
                letter = "F"

        dashboard_data.append({
            "Class": student_class.name,
            "Credits": student_class.credits,
            "Grades Entered": len(student_class.grades),
            "Average": average_text,
            "Letter Grade": letter
        })

    st.dataframe(dashboard_data, hide_index=True)

