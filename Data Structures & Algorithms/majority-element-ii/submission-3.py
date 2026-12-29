class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        # no more than two candidates given floor of n/3
        candidate_one = candidate_two = -10000000001
        counter_one = counter_two = 0
        for n in nums:
            if n == candidate_one:
                counter_one += 1
            elif n == candidate_two:
                counter_two += 1
            else:
                if counter_one == 0:
                    candidate_one = n
                    counter_one = 1
                elif counter_two == 0:
                    candidate_two = n
                    counter_two = 1
                else:
                    counter_one -= 1
                    counter_two -= 1
        # SECOND PASS
        ans = []
        counter_one = counter_two = 0
        for n in nums:
            if n == candidate_one:
                counter_one += 1
            elif n == candidate_two:
                counter_two += 1
        for (c, counter) in [(candidate_one, counter_one), (candidate_two, counter_two)]:
            if counter > math.floor(len(nums)/3):
                ans.append(c)
        return ans

    ## there are always at most two candidates for majority element 
    ## for each pass
    ## if n == one of the candidates, add the counter. else, decrement both
    ## if any of the candidate spots are open, n can be a candidate there
