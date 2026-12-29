class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # for each str in strs
        # build up char_freq where each index = alphabet letter
        # create a tuple from char_freq
        # use the tuple as a key in a hashmap 
        # each value is a list
        # at the very end, get the hashmap.values()
        
        anagram_map = defaultdict(list)
        for s in strs:
            char_freq = [0]*26
            for c in s:
                index = ord(c)-ord('a')
                char_freq[index] += 1
            anagram_map[tuple(char_freq)].append(s)
        return list(anagram_map.values())