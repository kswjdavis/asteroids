from player import Player
from asteroid import Asteroid
import pygame

pygame.init()

p = Player(100, 100)
a = Asteroid(100, 100, 20)

print(f"Player pos: {p.position}, radius: {p.radius}")
print(f"Asteroid pos: {a.position}, radius: {a.radius}")
print(f"Distance: {p.position.distance_to(a.position)}")
print(f"Sum radii: {p.radius + a.radius}")
print(f"Collision (should be True): {a.collides_with(p)}")

a2 = Asteroid(200, 200, 20)
print(f"Asteroid2 pos: {a2.position}")
print(f"Distance: {p.position.distance_to(a2.position)}")
print(f"Collision (should be False): {a2.collides_with(p)}")
