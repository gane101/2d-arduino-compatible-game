import math

class Vector:
	def __init__(self,x,y):
		self.x = x
		self.y = y

	def add(self,v):
		self.x += v.x
		self.y += v.y

	def sub(self,v):
		self.x -= v.x
		self.y -= v.y

	def mult(self,k):
		self.x *= k
		self.y *= k

	def div(self,k):
		self.x /= k
		self.y /= k

	def mag(self):
		return math.sqrt(self.x*self.x + self.y*self.y)

	def angle(self):
		return math.atan2(self.x,self.y)

	def setmag(self,l):
		m = self.mag()
		if l==0 or m==0:
			self.mult(0)
		else:
			self.mult(l/m)

	def copy(self):
		return Vector(self.x,self.y)

