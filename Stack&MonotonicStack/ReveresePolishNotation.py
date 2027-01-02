def evalRPN(tokens):
    stack=[]
    for token in tokens:
        if token in ["+","-","*","/"]:
            b=stack.pop()
            a=stack.pop()
            if token == "+":
                result= a+b
            elif token == "-":
                result= a-b
            elif token == "*":
                result= a*b
            elif token  == "/":
                result = int(a/b)
            stack.append(result)
        else:
            stack.append(int(token))
    return stack[-1]
if __name__ == "__main__":
    tokens = ["2", "1", "+", "3", "*"]
    print(evalRPN(tokens))
"""
I used stack pattern. According to problem, we need to create a empty stack and need to push one by one 
if one of the operators(+,-,*,/) is coincide we need to pop two operands first(b), then (a) and we need to do operation
two operand means if operator is "+" , then result will a+b so we need to push the result to stack ,
If no operators coincide then we need to push the each token by converting them as integer(int) because we take input
as string so that we can deal with both operators and operands both as same list of input
and finally return last element of the stack (i.e stack[-1]) so that we can get the result .
"""