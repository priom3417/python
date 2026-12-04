def remove_all_adjacent_duplicates(adj_string: str) -> str:
    stack = []
    result = ""
    for c in adj_string:
        stack.pop() if stack and c == stack[-1] else stack.append(c)
    for c in stack:
        result+=c
    return result;

print(remove_all_adjacent_duplicates("aaaaaaaa"))
print(remove_all_adjacent_duplicates("aaabaaaa"))
print(remove_all_adjacent_duplicates("abababaa"))
print(remove_all_adjacent_duplicates("abbaca"))
print(remove_all_adjacent_duplicates("azxxzy"))
print(remove_all_adjacent_duplicates("q"))
print(remove_all_adjacent_duplicates(""))
