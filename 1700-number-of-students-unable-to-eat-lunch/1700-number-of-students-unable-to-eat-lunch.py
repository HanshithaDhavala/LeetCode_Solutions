class Solution:
    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
        s1 = students
        s2 = sandwiches
        attempts = 0
        while len(s1) > 0 and attempts < len(s1):
            if s1[0] == s2[0]:
                s1.pop(0)
                s2.pop(0)
                attempts = 0
            else:
                front = s1.pop(0)
                s1.append(front)
                attempts += 1

        return len(s1)