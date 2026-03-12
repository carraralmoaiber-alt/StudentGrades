#Student.py - student object for Final project by Carrar Almoaiber

class Student:
    # constructor
    def __init__(self, sid, q1, q2, q3, q4, mid, probs, final):
        self._sid = sid
        self._quizzes = [q1, q2, q3, q4]
        self._mid = mid
        self._probs = probs
        self._final = final

        self._errmsg = ""
        self._valid = False

        self._qavg = 0
        self._cavg = 0
        self._lgrade = ""

    # ---------- set methods ----------
    def setStudentID(self, sid):
        self._sid = sid

    def setQuizScores(self, q1, q2, q3, q4):
        self._quizzes = [q1, q2, q3, q4]

    def setMidterm(self, mid):
        self._mid = mid

    def setProblems(self, probs):
        self._probs = probs

    def setFinal(self, final):
        self._final = final

    # only student id needs a matching get method
    def getStudentID(self):
        return self._sid

    def isValid(self):
        self._errmsg = ""
        self._valid = True

        # ---- validate student id ----
        if len(self._sid) != 9:
            self._errmsg += "Student ID must be 9 characters long. "
            self._valid = False
        elif self._sid[0] != 'A':
            self._errmsg += "Student ID must start with 'A'. "
            self._valid = False
        elif not self._sid[1:].isdigit():
            self._errmsg += "Student ID must only have digits after 'A'. "
            self._valid = False
        elif self._sid[1:] == "00000000":
            self._errmsg += "Student ID digits cannot all be zero. "
            self._valid = False

        # ---- validate all scores (0–125) ----
        all_scores = self._quizzes + [self._mid, self._probs, self._final]
        for s in all_scores:
            if not isinstance(s, (int, float)):
                self._errmsg += "All scores must be numeric. "
                self._valid = False
            elif s < 0 or s > 125:
                self._errmsg += "All scores must be between 0 and 125. "
                self._valid = False

        return self._valid

    def getErrorMsg(self):
        # return error message result
        return self._errmsg

    def calcStudent(self):
        # code to calculate quiz avg, course avg, and letter grade goes here
        if not self._valid:
            return

        # quiz average: drop lowest quiz
        qs = self._quizzes[:]
        qs.sort()
        self._qavg = sum(qs[1:]) / 3.0

        # no final required rule
        if self._qavg >= 90 and self._mid >= 90 and self._probs >= 90:
            self._cavg = (self._qavg + self._mid + self._probs) / 3.0
        else:
            self._cavg = (self._qavg * 0.50 +
                          self._mid * 0.15 +
                          self._probs * 0.10 +
                          self._final * 0.25)

        # letter grade
        if self._cavg >= 90:
            self._lgrade = "A"
        elif self._cavg >= 80:
            self._lgrade = "B"
        elif self._cavg >= 70:
            self._lgrade = "C"
        elif self._cavg >= 60:
            self._lgrade = "D"
        else:
            self._lgrade = "F"

    def getQuizAvg(self):
        # return calculated value if valid student has been received
        if self._valid:
            return self._qavg
        return None

    def getCourseAvg(self):
        # return calculated value if valid student has been received
        if self._valid:
            return self._cavg
        return None

    def getGrade(self):
        # return letter grade if valid student has been received
        if self._valid:
            return self._lgrade
        return None

    

