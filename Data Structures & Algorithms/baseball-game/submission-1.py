class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack=list()
        top=-1
        for x in operations:
            
            if x=='+':
                stack.append(int(stack[top]+stack[top-1]))
                top+=1
            elif x=='D':
                stack.append(int(stack[top]*2))
                top+=1
            elif x=='C':
                stack.pop()
                top-=1
            else:
                stack.append(int(x))
                top+=1
        return sum(stack)