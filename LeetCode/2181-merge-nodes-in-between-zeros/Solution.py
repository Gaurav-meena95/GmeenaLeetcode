# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeNodes(self, head: ListNode | None) -> ListNode | None:
        ans = ListNode(0)
        tail = ans
        temp = head.next
        curr = 0
        while temp:
            if temp.val == 0:
                tail.next = ListNode(curr)
                tail = tail.next
                curr = 0
            else:
                curr += temp.val
            temp = temp.next
        return ans.next