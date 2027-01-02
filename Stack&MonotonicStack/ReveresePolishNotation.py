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
    