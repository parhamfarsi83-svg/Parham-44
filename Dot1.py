import pygame
import random
import math

pygame.init()

safhe = pygame.display.set_mode((600, 400))

noghte_ha = []

for i in range(20):
    x = random.randint(50, 550)
    y = random.randint(50, 350)
    noghte_ha.append((x, y))

cx = sum(p[0] for p in noghte_ha) / 20
cy = sum(p[1] for p in noghte_ha) / 20

noghte_ha.sort(key=lambda p: math.atan2(p[1] - cy, p[0] - cx))

ejra = True

while ejra:
    safhe.fill("white")

    for i in range(20):
        pygame.draw.circle(safhe, "red", noghte_ha[i], 4)
        pygame.draw.line(safhe, "black", noghte_ha[i], noghte_ha[(i + 1) % 20], 1)

    for roydad in pygame.event.get():
        if roydad.type == pygame.QUIT:
            ejra = False

    pygame.display.update()

pygame.quit()
