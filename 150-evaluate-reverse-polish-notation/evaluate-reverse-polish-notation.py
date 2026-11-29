class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        ops = ['+', '-', '*', '/']

        for tok in tokens:
            if tok not in ops:
                stack.append(int(tok))
            else:
                b = stack.pop()
                a = stack.pop()
                
                if tok == '+':
                    stack.append(a + b)
                elif tok == '-':
                    stack.append(a - b)
                elif tok == '*':
                    stack.append(a * b)
                else: # tok == "/"
                    stack.append(int(a / b)) # truncates toward 0
        
        return stack[-1]