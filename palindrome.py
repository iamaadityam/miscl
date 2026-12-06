def palindrome(s):
    if len(s) <= 1:
        return True
    elif s[0] == s[-1]:
        s = s[1:-1]
        return palindrome(s)
    else:
        return False
s = input()
print(palindrome(s))