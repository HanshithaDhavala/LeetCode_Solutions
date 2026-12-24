# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def count(self,head:ListNode | None)->int:
        total = 0
        temp = head
        while temp is not None:
            total+=1
            temp = temp.next
        return total
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        total = self.count(head)
        temp = head
        for _ in range(total // 2):
            temp = temp.next
        return temp

        