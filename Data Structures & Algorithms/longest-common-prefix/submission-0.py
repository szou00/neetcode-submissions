class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        ## brute force: maintain a string, cross-check this string as u add each character
        ## improvement: remove the next char for each of them until u can't anymore
        
        ## sort by len so u optimize comparisons
        sorted_strs = sorted(strs, key=lambda p: len(p))
        longest_prefix = sorted_strs[0]
        i = 1
        while i < len(strs):
            if longest_prefix not in sorted_strs[i]:
                longest_prefix = longest_prefix[0: len(longest_prefix)-1]
                i = 1
            else:
                i += 1
        return longest_prefix

