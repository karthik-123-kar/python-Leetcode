class Solution:
    def isValid(self, s):
        stack = []

        for i in s:
            if i == '(' or i == '{' or i == '[':
                stack.append(i)

            else:
                if len(stack) == 0:
                    return False
                top = stack.pop() #define top here

                if i == ')' and top != '(':
                    return False
                if i == '}' and top != '{':
                    return False
                if i == ']' and top != '[':
                    return False

        return len(stack) == 0