import random

class Student:
    def __init__(self, index:int, points:int):
        self.index = index
        self.points = points

class Elective:
    def __init__(self, capacity:int, candidates:list[int]):
        self.capacity = capacity
        self.candidates = candidates
        self.rounds = 0
        self.stat = [0] * len(candidates)
    def __repr__(self):
        ret = "index\tpoints\telected\tprob\n"
        for i in range(len(self.candidates)):
            prob = round(self.stat[i]/self.rounds, 5) if self.rounds > 0 else float('nan')
            row = (str(i) + "\t" + 
                   str(self.candidates[i]) + "\t" +
                   str(self.stat[i]) +"\t" +
                   str(prob) + "\n")
            ret += row
        return ret
    def spawn_student_list(self):
        students = []
        for i in range(len(self.candidates)):
            students.append(Student(i, self.candidates[i]))
        return students
    def selector(self, student_list:list[Student]):
        points_sum = 0
        for student in student_list:
            points_sum += student.points
        seed = random.randint(0, points_sum - 1)
        for i in range(len(student_list)):
            seed -= student_list[i].points
            if seed < 0:
                return i
    def run(self):
        student_list = self.spawn_student_list()
        counter = self.capacity
        while counter and student_list:
            selected_index = self.selector(student_list)
            selected_student = student_list[selected_index]
            self.stat[selected_student.index] += 1
            student_list.pop(selected_index)
            counter -= 1
        self.rounds += 1

trial = Elective(3, [1, 2, 3, 5, 8])
for _ in range(100000):
    trial.run()
print(trial)