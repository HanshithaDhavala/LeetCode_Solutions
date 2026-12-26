from collections import deque
class Solution:
    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
        q = deque(students)
        i = 0
        failattempts = 0
        while q and failattempts<len(q):
            if q[0] == sandwiches[i]:
                q.popleft()
                i += 1
                failattempts = 0
            else:
                students = q.popleft()
                q.append(students)
                failattempts += 1
        return len(q)
        