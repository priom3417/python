# Thinking Start: 12:55
# Approaching Writing Start: 1:13
# Approach: Loop through the entire list. Sort each of the string and place in a dict: key = sorted string, [value] = [original string]. Check if a sorted string already exist in the dict. If exist, group them.
# finally return each of the list from the dict as a new list.

#Compleaxity:
# Time: O (n * k log k) -> O (10^4 * 100 * 2) -> String sort n log n
# Space: O (n) -> Dict may have n items

#Approach End: 1:21

def group_anagram(slist: str) -> list:

    if not isinstance(slist, list) or not slist:
        return []

    str_tracker = dict()
    for s in slist:
        sorted_str = "".join(sorted(s))
        if sorted_str in str_tracker:
            str_tracker[sorted_str].append(s)
        else:
            str_tracker[sorted_str] = [s]

    result = []
    for k, v in str_tracker.items():
        result.append(v)

    return result

print(group_anagram([""]))
print(group_anagram([]))
print(group_anagram(0))
print(group_anagram(1))
print(group_anagram(["eaat","teaa","tan","ate","nat","baaat"]))
print(group_anagram(["eaat","teaa","tan","ate","nat","baaat"]))

#code end: 1.44