
import unittest
from Student import Student, UndergraduateStudent, save_students, read_students, Grades_sort


class TestStudent(unittest.TestCase):

    # Test 1: Calculate average with valid grades
    def test_calculate_average(self):
        student = Student("Mohamed", "MH001")
        student.add_grades(80)
        student.add_grades(90)

        self.assertEqual(student.calculate_average(), 85)

    # Test 2: Reject invalid grades
    def test_invalid_grades(self):
        student = Student("Ahmed", "AH001")

        result = student.add_grades(120)

        self.assertFalse(result)
        self.assertEqual(student.get_grades(), [])

    # Test 3: Calculate average with no grades
    def test_no_grades(self):
        student = Student("Ali", "AL001")

        self.assertEqual(student.calculate_average(), 0)

    # Test 4: Save and read student records
    def test_read_students(self):
        student = UndergraduateStudent(
            "Omar", "OM001", "Electronic Engineering"
        )
        student.add_grades(78)
        student.add_grades(85)

        filename = "test_students.txt"

        save_students([student], filename)
        students = read_students(filename)

        self.assertEqual(len(students), 1)
        self.assertEqual(students[0].name, "Omar")
        self.assertEqual(students[0].get_grades(), [78, 85])
        self.assertEqual(students[0].major, "Electronic Engineering")

    # Test 5: Handle a missing file
    def test_missing_file(self):
        students = read_students("missing_test_file.txt")

        self.assertEqual(students, [])

    
    # Test 6: Sort students in ascending order
    def test_grades_sort_ascending(self):
        student1 = Student("Mohamed", "MH001")
        student1.add_grades(90)

        student2 = Student("Ahmed", "AH001")
        student2.add_grades(60)

        student3 = Student("Ali", "AL001")
        student3.add_grades(80)

        students = [student1, student2, student3]

        sorted_students = Grades_sort(students)

        self.assertEqual(
            [student.name for student in sorted_students],
            ["Ahmed", "Ali", "Mohamed"]
        )

    # Test 7: Handle students with equal averages
    def test_grades_sort_equal_averages(self):
        student1 = Student("Mohamed", "MH001")
        student1.add_grades(80)

        student2 = Student("Ahmed", "AH001")
        student2.add_grades(80)

        students = [student1, student2]

        sorted_students = Grades_sort(students)

        self.assertEqual(
            [student.name for student in sorted_students],
            ["Mohamed", "Ahmed"]
        )

    # Test 8: Sort an empty student list
    def test_grades_sort_empty_list(self):
        students = []

        sorted_students = Grades_sort(students)

        self.assertEqual(sorted_students, [])

    # Test 9: Sort a list containing one student
    def test_grades_sort_one_student(self):
        student = Student("Ali", "AL001")
        student.add_grades(85)

        students = [student]

        sorted_students = Grades_sort(students)

        self.assertEqual(len(sorted_students), 1)
        self.assertEqual(sorted_students[0].name, "Ali")
        self.assertEqual(sorted_students[0].calculate_average(), 85)


if __name__ == "__main__":
    unittest.main()
