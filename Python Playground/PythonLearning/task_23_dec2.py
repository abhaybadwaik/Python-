class lists:
    def __init__(self,number):
        self.number=number
    def odd_even(self):
        odd=[num for num in self.number if num%2!=0]
        even=[num for num in self.number if num%2==0]
        return odd,even
numbers=[1,2,3,4,5,6,7,8,9,10]
seperate=lists(numbers)
odd,even=seperate.odd_even()
print(odd)
print(even)