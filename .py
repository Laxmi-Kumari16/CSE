'''i=5
while i != 0:
	print('*'*i)
	i-=1'''
'''n=int(input())
for i in range(n,0,-1):
	print('*'*i)'''
'''n=int(input())
for i in range(n+1):
	print(' '*(n-i)+'*'*i)
class a:
	def show(self):
		return 'Hello'
print(a().show())'''
'''class a:
	c=0
	def __init__(self):
		a.c+=1
a()
a()
print(a.c)'''
'''class rec:
	def __init__(self,w,h):
		self.w=w
		self.h=h
	def area(self):
		return self.w*self.h
a=rec(4,3)
print(a)
print(a.area())'''
'''class a:
	return 'h'
class b(a):
	def greet(self):
o=b()
print(o.greet())'''
'''class A:
	def __len__(self):
		return 4
print(len(A()))'''
class a:
	def __init__(self):
		self.x=1
print(a.x)