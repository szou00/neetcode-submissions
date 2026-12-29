class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # ## SORT + COMPARE
        # ## turning into list = o(n), python built in sort uses timsort, which has o(nlogn)
        # ## time complexity: o(nlogn) 
        # ## space complexity: o(3n)
        # list_s = list(s)
        # list_t = list(t)

        # list_s.sort()
        # list_t.sort()

        # return list_s == list_t

        ## i can also put it in a set and compare 
        my_map = {}
        for char in s:
            if char not in my_map:
                my_map[char] = 1
            else:
                my_map[char] += 1
        for char in t:
            if char not in my_map or my_map[char] == 0:
                return False
            my_map[char] -= 1
        for (key, value) in my_map.items():
            if value != 0:
                return False
        return True