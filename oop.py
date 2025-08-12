class student:
	def __init__(self,div,name,rollno):
		self.div=div
		self.name=name
		self.rollno=rollno
		self.sk3=self.skill(97,85,71)
	def show(self):
		print(self.div,self.name,self.rollno)
		self.sk3.show()

	class skill:
		def __init__(self,speed,strength,focus):
			self.speed=speed
			self.strength=strength
			self.focus=focus	
		def show(self):
			print(self.speed,self.strength,self.focus)


s1=student(6,'dass',45)
s2=student(7,'david',46)	
s1.show()
s2.show()
sk1=student.skill(99,88,77)
sk2=student.skill(90,80,87)
sk1.show()	
sk2.show()
s1.sk3.show()
s2.sk3.show()
print(s1.sk3.speed)

