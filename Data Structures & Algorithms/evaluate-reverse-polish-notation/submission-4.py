class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        
        stack = []
        for x in tokens:
            if x.lstrip("-").isdigit():
                stack.append(int(x))
            elif isinstance(x, str):
                result = math.trunc(eval(f"{stack[-2]} {x} {stack[-1]}"))
                stack.pop()
                stack.pop()
                stack.append(result)
        
        return stack[0]