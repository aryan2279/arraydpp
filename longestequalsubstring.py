from collections import defaultdict

def longestEqualSubarray(nums, k):
    freq = defaultdict(int)
    left = res = 0
    max_freq = 0
    for right, val in enumerate(nums):
        freq[val] += 1
        max_freq = max(max_freq, freq[val])
        while (right - left + 1) - max_freq > k:
            freq[nums[left]] -= 1
            left += 1
        res = max(res, max_freq)
    return res

print(longestEqualSubarray([1,3,2,3,1,3], 2))  

