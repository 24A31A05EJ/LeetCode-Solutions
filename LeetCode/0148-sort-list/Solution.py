class Solution:
    def sortList(self, head: ListNode | None) -> ListNode | None:
        if not head or not head.next:
            return head

        # 1. Split the list into two halves
        mid = self.getMid(head)
        right = mid.next
        mid.next = None

        # 2. Recursively sort both halves
        left_sorted = self.sortList(head)
        right_sorted = self.sortList(right)

        # 3. Merge the sorted halves
        return self.merge(left_sorted, right_sorted)

    def getMid(self, head: ListNode) -> ListNode:
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow

    def merge(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        dummy = tail = ListNode()
        while l1 and l2:
            if l1.val < l2.val:
                tail.next = l1
                l1 = l1.next
            else:
                tail.next = l2
                l2 = l2.next
            tail = tail.next
        tail.next = l1 or l2
        return dummy.next