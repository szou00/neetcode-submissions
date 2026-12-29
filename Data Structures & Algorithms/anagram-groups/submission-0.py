class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # brute force: 
        # for every string, sort it....
        # o(n * nglogn)

        # anagrams = frequency 
        # o(26) array 
        # keys in dictionaries have to be immutable and hashable (dicts are not)
        # ord(x) gets you the ascii int value
        anagrams = defaultdict(list)
        for s in strs:
            chars = [0] * 26
            for c in s:
                chars[ord(c)-ord('a')] += 1
            anagrams[tuple(chars)].append(s)
        return list(anagrams.values())
        