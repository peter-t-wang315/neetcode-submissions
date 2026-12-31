class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        lar_sum, curr_sum, small_sum, small_curr_sum, total_sum = nums[0], 0, nums[0], 0, 0
        # Greedy algo
        # Same thing but for the smallest number
        if max(nums) < 0:
            return max(nums)

        for num in nums:
            if curr_sum < 0:
                curr_sum = 0
            if small_curr_sum > 0:
                small_curr_sum = 0
            
            curr_sum += num
            small_curr_sum += num
            total_sum += num

            lar_sum = max(lar_sum, curr_sum)
            small_sum = min(small_sum, small_curr_sum)
        
        return max(lar_sum, total_sum - small_sum)