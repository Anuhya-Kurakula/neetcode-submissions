class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack=[]
        for i in operations:
            if i=='C':
                stack.pop()
            elif i=='D':
                c = stack[-1]
                stack.append(2*c)
            elif i== '+':
                stack.append(stack[-1]+stack[-2])
            else:
                stack.append(int(i))
        return sum(stack)




            
        