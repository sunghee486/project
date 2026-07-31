# fourCalculator
class fourCal:
    def __init__(self, first, second):
        self.first = first
        self.second = second
    def add(self):
        result = self.first + self.second
        return result
    def mul(self):
        result = self.first * self.second
        return result
    def div(self):
        result = self.first / self.second
        return result
    def sub(self):
        result = self.first - self.second
        return result
    
a = fourCal(4,2)
"""print(a.add())
print(a.mul())
print(a.sub())
print(a.div())
"""
class MoreForuCal(fourCal):
	def pow(self): # pow메서드
		result = self.first ** self.second
		return result
# print('수행완료 ')


class safeFourcal(fourCal):
     def div(self):
          if self.second == 0:
               return 0
          else:
               return self.first / self.second
b = safeFourcal(4,0)
print(b.div())