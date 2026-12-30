class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        a, b = {}, {}
        for i in range(len(s)):
            a[s[i]] = a[s[i]] + 1 if s[i] in a else 1
            b[t[i]] = b[t[i]] + 1 if t[i] in b else 1
        for key in a:
            if key not in b:
                return False
            if b[key] != a[key]:
                return False
        return True