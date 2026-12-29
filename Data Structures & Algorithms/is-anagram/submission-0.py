class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ## SORT + COMPARE
        ## turning into list = o(n), python built in sort uses timsort, which has o(nlogn)
        ## time complexity: o(nlogn) 
        ## space complexity: o(3n)
        list_s = list(s)
        list_t = list(t)

        list_s.sort()
        list_t.sort()

        return list_s == list_t