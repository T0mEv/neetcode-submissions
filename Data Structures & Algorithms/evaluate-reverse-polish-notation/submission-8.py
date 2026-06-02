class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        operations = {
            "+": lambda a,b: a + b,
            "-": lambda a,b: a - b,
            "*": lambda a,b: a * b,
            "/": lambda a,b: a / b
        }

        stack = []
        for x in tokens:
            if x.lstrip("-").isdigit():
                stack.append(int(x))
            else:
                result = math.trunc(operations[x](stack[-2], stack[-1]))
                stack.pop()
                stack.pop()
                stack.append(result)
        
        return stack[0]