def find_all_substrings(s):
    n = len(s)
    substrings = []
    for i in range(n):
        for j in range(i + 1, n + 1):
            substrings.append(s[i:j])
    return substrings

input_str = str(input("Enter a string : "))
result = find_all_substrings(input_str)
print(result)