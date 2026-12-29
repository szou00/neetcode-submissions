class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        # two pointers
        # one way: store nums2 into nums1, then use insertion sort xd
        # another way: use a temporary array so that we can mergesort without overwriting
        # third way: merge from the back - no extra space

        pointer = len(nums1)-1
        pointer_one = m-1
        pointer_two = n-1
        while pointer_two >= 0:
            if pointer_one >= 0 and nums1[pointer_one] >= nums2[pointer_two]:
                nums1[pointer] = nums1[pointer_one]
                pointer_one -= 1
            else:
                nums1[pointer] = nums2[pointer_two]
                pointer_two -= 1
            pointer -= 1



        