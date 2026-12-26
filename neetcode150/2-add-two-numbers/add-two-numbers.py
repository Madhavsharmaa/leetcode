# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        l1_val=''
        while l1:
            l1_val+=str(l1.val)
            l1=l1.next
        

        l2_val=''
        while l2:
            l2_val+=str(l2.val)
            l2=l2.next

        total = int(l1_val[::-1]) + int(l2_val[::-1])


        dummy=ListNode()
        curr=dummy
        for i in str(total)[::-1]:
            curr.next=ListNode(int(i))
            curr=curr.next

        return dummy.next



        


    

  

        