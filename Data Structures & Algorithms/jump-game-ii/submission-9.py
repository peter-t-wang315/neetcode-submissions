class Solution:
    def jump(self, nums: List[int]) -> int:
        i = 0
        jump_range = nums[0]
        largest_jump_range = 0
        jump_count = 0

        if len(nums) == 1:
            return 0

        while i < len(nums)-1:
            # take current i, go through its range of options
            for j in range(jump_range+1):
                if j+i > len(nums)-1:
                    break
                # find option that can travel the furthest given its position
                largest_jump_range = max(largest_jump_range, nums[i+j] - (jump_range - j))
            # move i to end of range and set new range of options to check
            i += jump_range
            jump_range = largest_jump_range
            jump_count += 1
            largest_jump_range = 0
        
        return jump_count