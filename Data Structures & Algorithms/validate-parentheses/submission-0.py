class Solution:
    def isValid(self, s: str) -> bool:
        dict_for_p = {")" : "(", "]" : "[", "}" : "{"}
        stack = []
        for c in s:
            if c in dict_for_p:
                if stack and stack[-1] == dict_for_p[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        if not stack:
            return True
        else:
            return False
            