
class Solution(object):
    def swapPairs(self, head):

        if not head or not head.next:
            return head

        temp = head
        head = head.next

        temp.next = self.swapPairs(head.next)
        head.next = temp

        return head