from typing import Optional, Union

class MinStack:

    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, value: int) -> None:
        self.stack.append(value)

        if self.min_stack == []:
            self.min_stack.append(value)

        elif value <= self.min_stack[-1]:
            self.min_stack.append(value)


    def pop(self) -> None:
        
        elem = self.stack.pop()
        
        if self.min_stack[-1] == elem:
            self.min_stack.pop()

    def top(self) -> Union[int, list]:
        return self.stack[-1]

    def getMin(self) -> Optional[int]:
        return self.min_stack[-1]
        

def main():
    obj = MinStack()
    obj.push(0)
    obj.push(1)
    obj.push(0)
    obj.getMin()
    obj.pop()
    obj.getMin()
    obj.pop()
    obj.getMin()
    obj.pop()
    obj.push(-2)
    obj.push(-1)
    obj.push(-2)
    obj.getMin()
    obj.pop()
    obj.top()
    obj.getMin()
    obj.pop()
    obj.getMin()
    obj.pop()
  
if __name__ == '__main__':
    main()