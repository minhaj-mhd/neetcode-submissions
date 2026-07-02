class Solution:
    def isPalindrome(self, s: str) -> bool:
        left_ptr = 0
        right_ptr = len(s)-1
        while right_ptr>left_ptr:
            if s[left_ptr].isalnum() == False:
                left_ptr = left_ptr + 1
                continue
            if s[right_ptr].isalnum() == False:
                right_ptr = right_ptr - 1
                continue
            if s[left_ptr].lower() != s[right_ptr].lower():
                return False
            else:
                left_ptr= left_ptr+1
                right_ptr = right_ptr-1
        return True