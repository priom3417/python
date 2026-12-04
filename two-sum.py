# Given an array of integers nums and an integer target, return the indices of the two numbers that add up to target. Exactly one solution exists, and you may not use the same element twice.
# nums = [2,7,11,15], target = 9 → [0,1]
# nums = [3,2,4], target = 6 → [1,2]
# nums = [3,3], target = 6 → [0,1]

def find_two_sum(nums: list, target: int) -> list:
    index_of = dict()
    for i, d in enumerate(nums):
        required_num = target - d
        if required_num in index_of: return [index_of[required_num], i]
        index_of[d] = i
    return []

print(find_two_sum([2,7,-3,0], -1))
print(find_two_sum([2,7,11,15], 17))
print(find_two_sum([2,7,11,15], 170))
print(find_two_sum([], 0))
