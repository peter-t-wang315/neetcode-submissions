class Solution:
    def canJump(self, nums: List[int]) -> bool:
        target = len(nums)-1

        # iterate backwords through nums
        for i in range(len(nums)-2, -1, -1):
            # if curr_num + i can reach end of list, update end of list target
            if nums[i] + i >= target:
                target = i
        
        # if end of list target is 0 by end of this we can't make it
        return target == 0