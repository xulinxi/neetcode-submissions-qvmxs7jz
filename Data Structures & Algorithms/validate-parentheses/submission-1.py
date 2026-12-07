class Solution:
    def isValid(self, s: str) -> bool:
        """
        "[]"
         |
        stack:

        open: add to stack
        close: if stack and stack's last (pop) is matching, else: return false

        return false if stack is not empty (lingering open)
        """
        stack = []
        open_brackets = ["[", "{", "("]

        for c in s:
            if c in open_brackets:
                stack.append(c)
       

            elif stack and c == "]" and stack[-1] == "[":
                stack.pop()
            elif stack and c == "}" and stack[-1] == "{":
                stack.pop()
            elif stack and c == ")" and stack[-1] == "(":
                stack.pop()
            else:
                return False




        if len(stack) == 0:
            return True
        else:
            return False
        