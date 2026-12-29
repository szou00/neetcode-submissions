class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        hashmap = defaultdict(int)
        for n in nums:
            hashmap[n] += 1
        sorted_elements = sorted(hashmap.items(), key=lambda item: item[1])
        print(sorted_elements)
        return sorted_elements[len(sorted_elements)-1][0]

        