class Solution:
    def isValid(self, s: str) -> bool:
        # Build a stack with left braces
        # When you get a right brace, pop off stack and
        # ensure it is the left matching brace for your right brace
        # If stack is empty at end, string is valid
        stack = []
        for char in s:
            if char == '(' or char == '{' or char == '[':
                stack.append(char)
                continue
            if stack:
                poppedChar = stack.pop()
            else:
                poppedChar = True
            if self.getLeftMatch(char) != poppedChar:
                return False
        if not stack:
            return True
        else:
            return False


    def getLeftMatch(self, right: str) -> str:
        if right == ')':
            return '('
        if right == '}':
            return '{'
        if right == ']':
            return '['
        else:
            return None
        