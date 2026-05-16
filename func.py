import math

class Vector:
	def __init__(self,x,y):
		self.x = x
		self.y = y

	def add(v):
		self.x += v.x
		self.y += v.y

	def sub(v):
		self.x -= v.x
		self.y -= v.y

	def mult(k):
		self.x *= k
		self.y *= k

	def div(k):
		self.x /= k
		self.y /= k

	def mag():
		return math.sqrt(self.x*self.x + self.y*self.y)

	def angle():
		return math.atan2(self.x,self.y)

	def copy():
		return Vector(self.x,self.y)

