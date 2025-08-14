def isSubsequence(arr1, arr2):
    i = j = 0
    while i < len(arr1) and j < len(arr2):
        if arr1[i] == arr2[j]:
            i += 1
        j += 1
    return i == len(arr1)

print(isSubsequence([1,3,5], [1,2,3,4,5]))  
