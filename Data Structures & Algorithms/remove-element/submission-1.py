class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        p1 = 0
        p2 = len(nums)-1
        while p2 >= p1:
            if nums[p1] == val:
                print("equal", p1, p2, nums)
                nums[p1] = nums[p2]
                nums[p2] = val
                p2 -= 1
            else:
                print("not equal", p1, p2, nums)
                p1 += 1
        return p1
            
            