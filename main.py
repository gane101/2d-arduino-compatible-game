import pygame
import func
import math
import random

pygame.init()
screen = pygame.display.set_mode((800,500))
done = False

bullets = []

class Player:
	def __init__(self,x,y):
		self.pos = func.Vector(x,y)
		self.vel = func.Vector(0,0)
		self.speed = 0.08
		self.bullets = 6
		self.radius = 10
		self.health = 100

	def show(self):
		pygame.draw.ellipse(screen,(255,255,255),(self.pos.x-self.radius,self.pos.y-self.radius,self.radius*2,self.radius*2))

	def move(self,direction):
		self.vel = direction.copy()
		self.vel.setmag(self.speed)
		self.pos.add(self.vel)

	def shoot(self,bodies):
		closest = bodies[0]
		min_dist = closest.dist(self.pos)
		for b in bodies:
			if b.dist(self.pos) < min_dist:
				closest = b
				min_dist = b.dist(self.pos)
		temp = closest.pos.copy()
		temp.sub(self.pos)
		bullets.append(Bullet(self.pos.x,self.pos.y,temp))

class Bullet:
	def __init__(self,x,y,direction):
		self.pos = func.Vector(x,y)
		self.vel = direction.copy()
		self.speed = 0.3
		self.vel.setmag(self.speed)
		self.radius = 3
		self.used = False

	def show(self):
		pygame.draw.ellipse(screen,(0,255,255),(self.pos.x-self.radius,self.pos.y-self.radius,self.radius*2,self.radius*2))

	def update(self,bodies):
		self.pos.add(self.vel)
		for i in range(len(bodies)):
			if bodies[-i-1].dist(self.pos) < bodies[-i-1].radius:
				del bodies[-i-1]
				self.used = True
				break


class Enemy:
	def __init__(self,x,y):
		self.pos = func.Vector(x,y)
		self.vel = func.Vector(0,0)
		self.speed = 0.04
		self.radius = 10

	def show(self):
		pygame.draw.ellipse(screen,(255,0,0),(self.pos.x-self.radius,self.pos.y-self.radius,self.radius*2,self.radius*2))

	def dist(self,pos):
		return math.sqrt( (self.pos.x-pos.x)*(self.pos.x-pos.x) + (self.pos.y-pos.y)*(self.pos.y-pos.y) )

	def update(self,bodies,direction):
		self.vel = direction.copy()
		self.vel.setmag(self.speed)
		self.pos.add(self.vel)
		for b in bodies:
			if b == self:
				continue
			if self.dist(b.pos) < self.radius*2:
				temp = self.pos.copy()
				temp.sub(b.pos)
				temp.setmag(self.radius*2 - self.dist(b.pos) + 1)
				self.pos.add(temp)


p = Player(400,250)

enemies = []

for i in range(10):
	enemies.append(Enemy(random.random()*800,random.random()*500))

shooting = False

while not done:
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			done = True
		if event.type == pygame.MOUSEBUTTONDOWN:
			shooting = True
		# print(event)
	screen.fill((128,128,128))
	p.show()

	m = func.Vector(pygame.mouse.get_pos()[0],pygame.mouse.get_pos()[1])
	m.sub(p.pos)
	p.move(m)

	test = enemies[0]

	for e in enemies:
		v = func.Vector(e.pos.x-p.pos.x , e.pos.y-p.pos.y)
		v.mult(-1)
		e.update(enemies,v)
		e.show()

	if shooting:
		p.shoot(enemies)
		enemies.append(Enemy(800,500))

	i = 0
	while i < len(bullets):
		b = bullets[-i-1]
		if b.pos.x > 800 or b.pos.x < 0 or b.pos.y < 0 or b.pos.y > 500:
			del bullets[-i-1]
			continue
		b.update(enemies)
		if b.used:
			del bullets[-i-1]
			continue
		b.show()
		i += 1

	pygame.display.flip()


