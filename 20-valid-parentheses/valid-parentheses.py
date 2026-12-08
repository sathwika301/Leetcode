class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        pairs={')':'(',']':'[','}':'{'}
        for ch in s:
            if ch in pairs.values():
                stack.append(ch)
            else:
                if ch in pairs:
                    if not stack or stack.pop()!=pairs[ch]:
                        return False
        return not stack