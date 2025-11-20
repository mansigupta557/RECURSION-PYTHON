
def reverse_str(s):
    if s == "":
        return ""
    return reverse_str(s[1:]) + s[0]

S = input()
print(reverse_str(S))
