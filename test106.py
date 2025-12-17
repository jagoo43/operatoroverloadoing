class number:
    def __init__(self,value):
        self.value=value
    def __eq__(self, other):
        return self.value== other.value
    def __lt__(self, other):
        return self.value <other.value
ob1=number(3)
ob2=number(4)
print(ob1<ob2)
print(ob2==ob1)
