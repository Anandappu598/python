class Math:
    def add(self, num1, num2, num3=0):
        return num1 + num2 + num3
    
math = Math()
print(math.add(num1=5, num2=10))
print(math.add(num1=10, num2=15, num3=20))