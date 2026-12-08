def is_anagram(s: str, t: str) -> bool:
    if len(s) != len(t): return False
    cnt_tracer = 26 * [0]
    for a, b in zip(s, t):
        cnt_tracer[ord(a) - ord('a')] += 1
        cnt_tracer[ord(b) - ord('a')] -= 1
    return all(x == 0 for x in cnt_tracer)

print(is_anagram("a", "a"))
print(is_anagram("aaab", "baaa"))
print(is_anagram("aabbcv", "ava"))
print(is_anagram("ab", "ac"))
print(is_anagram("abc", "cba"))


# s = "rat", t = "car" দিয়ে 26-array version-এর trace টেবিল
# when loop_index == 0 -> r = 1, c = -1
# when loop_index == 1 -> a = 1, a = 0
# when loop_index == 2 -> t = 1, r = 0