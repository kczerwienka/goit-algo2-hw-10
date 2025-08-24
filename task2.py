class Teacher:
    def __init__(self, first_name, last_name, age, email, can_teach_subjects):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = set(can_teach_subjects)
        self.assigned_subjects = set()

    def __repr__(self):
        return f"{self.first_name} {self.last_name} ({self.age})"


def create_schedule(subjects, teachers):
    remaining_subjects = set(subjects)
    schedule = []

    while remaining_subjects:
        # Choose teacher who covers most remaining subjects, tie-break by youngest
        best_teacher = max(
            teachers,
            key=lambda t: (len(t.can_teach_subjects & remaining_subjects), -t.age)
        )

        covered = best_teacher.can_teach_subjects & remaining_subjects
        if not covered:
            # No teacher can cover remaining subjects
            return None

        best_teacher.assigned_subjects = covered
        schedule.append(best_teacher)
        remaining_subjects -= covered

    return schedule


if __name__ == '__main__':
    # Set of required subjects
    subjects = {'Mathematics', 'Physics', 'Chemistry', 'Computer Science', 'Biology'}

    # List of teachers
    teachers = [
        Teacher("Alexander", "Evans", 45, "a.evans@example.com", {"Mathematics", "Physics"}),
        Teacher("Maria", "Peterson", 38, "m.peterson@example.com", {"Chemistry"}),
        Teacher("George", "Collins", 50, "g.collins@example.com", {"Computer Science", "Mathematics"}),
        Teacher("Natalie", "Stevens", 29, "n.stevens@example.com", {"Biology", "Chemistry"}),
        Teacher("Daniel", "Brown", 35, "d.brown@example.com", {"Physics", "Computer Science"}),
        Teacher("Helen", "Grant", 42, "h.grant@example.com", {"Biology"}),
    ]

    # Create schedule
    schedule = create_schedule(subjects, teachers)

    # Output
    if schedule:
        print("Class Schedule:")
        for teacher in schedule:
            print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} years old, email: {teacher.email}")
            print(f"   Teaches subjects: {', '.join(teacher.assigned_subjects)}\n")
    else:
        print("It is impossible to cover all subjects with the available teachers.")
