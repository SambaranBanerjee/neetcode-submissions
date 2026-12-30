# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        tail = head
        length = 0
        while tail:
            length += 1
            tail = tail.next

        target = length - n
        tail = head
        count = 0
        while tail:
            if tail and target == 0:
                tmp = head
                head = head.next
                tmp.next = None
            if tail and count == target - 1:
                tmp1 = tail.next.next
                tmp2 = tail.next
                tail.next = tmp1
                tmp2.next = None
            tail = tail.next
            count += 1
            
        return head