def validParentheses(s):
    stack=[]
    pairs={
        ')':'(',
        '}':'{',
        ']':'['
    }
    for char in s:
        if char in '({[':
            stack.append(char)
        else:
            if not stack or stack[-1]!=pairs[char]:
                return False
            stack.pop()
    return not stack

if __name__ == "__main__":
    s = "([])"
    print(validParentheses(s))
    