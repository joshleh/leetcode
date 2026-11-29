class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []

        operators = {
            '+': lambda a, b: a + b,
            '-': lambda a, b: b - a,
            '*': lambda a, b: a * b,
            '/': lambda a, b: int(b/a)
        }

        for t in tokens:
            if t not in operators:
                stack.append(int(t))
            else:
                a = stack.pop()
                b = stack.pop()
                stack.append(operators[t](a, b))

        return stack[0]