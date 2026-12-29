class Solution:
    def validPalindrome(self, s: str) -> bool:
        ## two pointers
        ## if not palindrome, try moving ahead either top or bottom
        
        s = "".join(c.lower() for c in s if c.isalnum())
        return self.validPalindromeHelper(s, 0, len(s)-1, 0)

    # don't pass in string itself, pass in indeces 
    def validPalindromeHelper(self, s:str, start:int, end:int, skipped:int) -> bool:
        if (skipped > 1):
            return False
        if (start > end):
            return True
        if (s[start] == s[end]):
            return self.validPalindromeHelper(s,start+1, end-1, skipped)
        return self.validPalindromeHelper(s,start+1, end, skipped+1) or self.validPalindromeHelper(s,start, end-1, skipped+1)