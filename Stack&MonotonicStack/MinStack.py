class MinStack:
    def __init__(self):
        self.stack=[]
        self.minStack=[]
    def push(self,value):
        self.stack.append(value)
        if not self.minStack or value<=self.minStack[-1]:
            self.minStack.append(value)
    def pop(self):
        removed=self.stack.pop()
        if removed==self.minStack[-1]:
            self.minStack.pop()
    def top(self):
        return self.stack[-1]
    def getMin(self):
        return self.minStack[-1]
    
obj = MinStack()

obj.push(-2)
obj.push(0)
obj.push(-3)

print(obj.getMin())  

obj.pop()

print(obj.top())    
print(obj.getMin())  
"""
Thse problem is solved using Stack pattern(two-stack approach). We implemented four different functions because the problem specialifically
mentioned it so we definitely need to use four functions we create a class to handle all four functions
remember Complexity analysis
Operation	Time complexity
push()	    O(1)
pop()	    O(1)
top()   	O(1)
getMin()	O(1)
Space complexity: O(n).
"""