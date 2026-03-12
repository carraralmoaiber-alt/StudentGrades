# Final project - StudentGrades (user interface)

from UserInput import UserInput as UI
from Student import Student
import os


def getStudentFromFile():
    """List .stu files, let user pick by number, and return a Student object (or None)."""

    # find all .stu files in the current folder
    files = [f for f in os.listdir('.') if f.lower().endswith('.stu')]

    if len(files) == 0:
        print("No student files found.")
        return None

    print("Student files found:")
    for idx, fname in enumerate(files, start=1):
        sid = os.path.splitext(fname)[0]  # strip .stu
        print(f"{idx}: {sid}")

    # ask which file # to use
    choice = int(UI.getValue(f"Select student file #: ", 'f', 1, len(files)))
    fname = files[choice - 1]
    sid = os.path.splitext(fname)[0].upper()

    # read scores from chosen file
    with open(fname, "r") as f:
        lines = [line.strip() for line in f if line.strip() != ""]

    # each line should be one score: Q1, Q2, Q3, Q4, Mid, Problems, Final
    scores = [float(x) for x in lines]
    while len(scores) < 7:
        scores.append(0.0)

    q1, q2, q3, q4, mid, probs, final = scores[:7]

    print(f"\nData read for student {sid}")
    print(f"Quiz 1 score = {q1}")
    print(f"Quiz 2 score = {q2}")
    print(f"Quiz 3 score = {q3}")
    print(f"Quiz 4 score = {q4}")
    print(f"Mid-Term exam score = {mid}")
    print(f"Problems score = {probs}")
    print(f"Final Exam score = {final}\n")

    return Student(sid, q1, q2, q3, q4, mid, probs, final)


def main():
    print("Welcome to the grade calculator.")
    # gradesum stores totals for A's, B's, C's, D's, and F's in that order
    gradesum = [0, 0, 0, 0, 0]

    sid = str(input("Student ID ('q' to quit or 'f' to load from student file): ")).upper()
    while not sid.startswith("Q"):
        if sid.startswith("F"):
            # select and read values from file
            s = getStudentFromFile()
            if s is None:
                # if something went wrong, re-prompt
                sid = str(input("\nStudent ID ('q' to quit or 'f' to load from student file): ")).upper()
                continue
        else:
            # get student id and scores via user input
            student_id = sid  # already upper-cased

            q1 = UI.getValue("Quiz 1 score = ", 'f', 0, 125)
            q2 = UI.getValue("Quiz 2 score = ", 'f', 0, 125)
            q3 = UI.getValue("Quiz 3 score = ", 'f', 0, 125)
            q4 = UI.getValue("Quiz 4 score = ", 'f', 0, 125)

            mid = UI.getValue("\nMid-Term exam score = ", 'f', 0, 125)
            probs = UI.getValue("\nProblems score = ", 'f', 0, 125)
            final = UI.getValue("Final Exam score = ", 'f', 0, 125)

            s = Student(student_id, q1, q2, q3, q4, mid, probs, final)

        # instantiate student object as 's' (done above)
        # display comprehensive error message if student fails validation
        # or individual results
        if not s.isValid():
            print(s.getErrorMsg())
        else:
            s.calcStudent()
            qavg = s.getQuizAvg()
            cavg = s.getCourseAvg()
            grade = s.getGrade()

            print(f"Student # {s.getStudentID()} earned a quiz average of  {qavg:.2f}, "
                  f"a course average of  {cavg:.2f}, and a letter grade of: {grade}.")

            # store new result in grade summary count list
            if grade == "A":
                gradesum[0] += 1
            elif grade == "B":
                gradesum[1] += 1
            elif grade == "C":
                gradesum[2] += 1
            elif grade == "D":
                gradesum[3] += 1
            elif grade == "F":
                gradesum[4] += 1

        sid = str(input("\nStudent ID ('q' to quit or 'f' to load from student file): ")).upper()

    # use a loop to process and print the grade summary results for the session
    print("\nGrade Summary:")
    letters = ["A", "B", "C", "D", "F"]
    for i in range(len(letters)):
        print(f"{letters[i]} = {gradesum[i]}")

    print("\nThanks for using the grade calculator!")


if __name__ == "__main__":
    main()


    

