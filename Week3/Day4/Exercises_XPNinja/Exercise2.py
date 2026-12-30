# Quantum realm

import random


class QuantumParticle:
	particle_count = 0

	def __init__(self, x=None, p=None):
		QuantumParticle.particle_count += 1
		self.name = f"p{QuantumParticle.particle_count}"

		self.x = x if x is not None else random.randint(1, 10000)
		self.momentum_value = p if p is not None else random.random()
		self.spin_value = random.choice([-0.5, 0.5])

		self.entangled_particle = None

	def disturbance(self):
		self.x = random.randint(1, 10000)
		self.momentum_value = random.random()
		print("Quantum Interferences!!")

	def position(self):
		measured_position = random.randint(1, 10000)
		self.x = measured_position
		print(f"Position: {measured_position}")
		self.disturbance()
		return measured_position

	def momentum(self):
		measured_momentum = random.random()
		self.momentum_value = measured_momentum
		print(f"Momentum: {measured_momentum}")
		self.disturbance()
		return measured_momentum

	def spin(self):
		measured_spin = random.choice([-0.5, 0.5])
		self.spin_value = measured_spin

		if self.entangled_particle is not None:
			self.entangled_particle.spin_value = -measured_spin

		print(f"Spin: {measured_spin}")

		if self.entangled_particle is not None:
			print(
				f"{self.entangled_particle.name} spin is now "
				f"{self.entangled_particle.spin_value}"
			)

		self.disturbance()
		return measured_spin

	def entangle(self, other):
		if not isinstance(other, QuantumParticle):
			raise TypeError("Only QuantumParticle objects can be entangled.")

		if other is self:
			raise ValueError("A particle cannot be entangled with itself.")

		self.entangled_particle = other
		other.entangled_particle = self

		print(
			f"Particle {self.name} is now in quantum entanglement "
			f"with Particle {other.name}"
		)
		print("Spooky Action at a Distance !!")

	def __repr__(self):
		return (
			f"QuantumParticle(name={self.name}, "
			f"position={self.x}, "
			f"momentum={self.momentum_value:.3f}, "
			f"spin={self.spin_value})"
		)


# Testing
p1 = QuantumParticle(x=1, p=5.0)
p2 = QuantumParticle(x=2, p=5.0)

print(p1)
print(p2)

p1.entangle(p2)

print("\nMeasuring p1 spin:")
p1.spin()

print("\nChecking both particles:")
print(p1)
print(p2)

print("\nMeasuring position:")
p1.position()

print("\nMeasuring momentum:")
p2.momentum()
