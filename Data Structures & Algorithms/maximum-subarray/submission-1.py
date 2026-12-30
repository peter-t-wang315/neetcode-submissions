class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # lar_sum, curr_sum = 0, 0

        # if max(nums) < 0:
        #     return max(nums)

        # # iterate over nums
        # for num in nums:
        #     # if adding to sum puts us under 0, see if it's the largest sum we've seen
        #     if num < 0 and curr_sum > lar_sum:
        #         lar_sum = curr_sum
            
        #     curr_sum += num
        #     if curr_sum < 0:
        #         curr_sum = 0
        
        # return max(curr_sum, lar_sum)


        # practicing the more optimal walk
        lar_sum, curr_sum = nums[0], 0
        for num in nums:
            if curr_sum < 0:
                curr_sum = 0
            curr_sum += num
            lar_sum = max(lar_sum, curr_sum)
        
        return lar_sum