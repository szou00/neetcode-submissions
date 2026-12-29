import string

class Solution:
    def isPalindrome(self, s: str) -> bool:
        alphanumeric_set = set(string.ascii_letters + string.digits)
        s = "".join(c.lower() for c in s if c in alphanumeric_set)

        start = 0
        end = len(s)-1

        while (start < end):
            if not (s[start] == s[end]):
                return False
            start += 1
            end -= 1
        return True