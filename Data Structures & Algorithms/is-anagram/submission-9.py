class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        a, b = {}, {}
        for c in s:
            a[c] = a[c] + 1 if c in a else 1
        for c in t:
            b[c] = b[c] + 1 if c in b else 1
        for key in a:
            if not (key in b and b[key] == a[key]):
                return False
        return True