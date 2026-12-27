class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        s = s.replace(" ", "")
        s = "".join(c for c in s.lower() if c.isalnum())
        slen = len(s)
        first_pointer = 0
        last_pointer = slen - 1
        for _ in range(slen // 2):
            if s[first_pointer] == s[last_pointer]:
                first_pointer += 1
                last_pointer -= 1
            else:
                return False
        return True
        


