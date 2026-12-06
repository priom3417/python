def is_anagram(s: str, t: str) -> bool:

    if len(s) != len(t): return False

    index_dict = dict()
    for c in t:
        if c in index_dict:
            index_dict[c] += 1
        else:
            index_dict[c] = 1

    for c in s:
        if c in index_dict:
            if index_dict[c] == 1:
                del index_dict[c]
            else:
                index_dict[c] -= 1
        else:
            return False

    return index_dict == dict()


print(is_anagram("a", "a"))
print(is_anagram("aaab", "baaa"))
print(is_anagram("aabbcv", "ava"))
print(is_anagram("ab", "ac"))
print(is_anagram("abc", "cba"))

#কোডের নিচে "aab", "abb" input-এ লাইন ধরে ধরে dictionary-র অবস্থা দেখাও।
# index_dict = {"a": 1, "b": 2}
# loop index a: del from dict -> {"b": 2}
# loop index b: no such key -> Return False