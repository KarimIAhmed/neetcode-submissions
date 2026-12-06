class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack=[]
        for string in tokens:
            try:
                stack.append(int(string))
            except ValueError:
                if string == '+':
                    stack.append(stack.pop()+stack.pop())
                elif string == '-':
                    num1=stack.pop()
                    num2=stack.pop()
                    stack.append(num2-num1)
                elif string == '*':
                    stack.append(stack.pop()*stack.pop())
                elif string == '/':
                    num1=stack.pop()
                    num2=stack.pop()                    
                    stack.append(int(num2/num1))
        return stack[-1]