from itertools import combinations

def maxProduct(nums):
    max_prod = 0
    for mask1 in range(1, 1 << len(nums)):
        seq1 = [nums[i] for i in range(len(nums)) if mask1 & (1 << i)]
        seq2 = [nums[i] for i in range(len(nums)) if not (mask1 & (1 << i))]
        if seq1 and seq2:
            max_prod = max(max_prod, sum(seq1) * sum(seq2))
    return max_prod

print(maxProduct([2,3,5,1,4]))  

