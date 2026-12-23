class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for char in s:
            print(stack)
            if char == "(" or char == "{" or char == "[":
                stack.append(char)
                print(1)
            elif stack != []:
                if stack[-1] == "(" and char == ")" or stack[-1] == "{" and char == "}" or stack[-1] == "[" and char == "]":
                    stack.pop()
                    print(2)
                else:
                    return False
            else:
                print(3)
                return False
        print(stack)
        return not stack