class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        largest = count = 0
        gt = None
        if len(arr) < 2:
            return len(arr)

        # iterate to arr-1
        for i in range(len(arr)-1):
            # we are in a turbulent subarray
            # if gt and next number is gt, if !gt and next number is lt
            if (gt is True and arr[i] < arr[i+1]) or (gt is False and arr[i] > arr[i+1]):
                # increment count
                count += 1
                # flip gt
                gt = not gt
            # we are not in a turbulent subarray
            # else
            elif arr[i] == arr[i+1]:
                count = 1
                gt = None
            else:
                count = 2
                gt = arr[i] > arr[i+1]

            # largest check
            largest = max(largest, count)
        
        return largest