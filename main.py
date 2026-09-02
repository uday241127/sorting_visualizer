import pygame
import sys
import random
import numpy as np

n=int(input("n= "))
w=900
h=500
pygame.init()
screen=pygame.display.set_mode((w,h))
pygame.display.set_caption("sorting_vis")

run=True
clock=pygame.time.Clock()



def random_gen():
    arr=np.random.randint(1,400,n)
    return arr

def draw_bars(screen,arr):
    screen.fill((0,0,0))
    x=0
    for i in arr:
        pygame.draw.rect(screen,(255,100,100),(x,h-i,w/(2*n),i))
        x=x+2*(w/(2*n))


arr=random_gen()



while run:
    
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_r:
                arr=random_gen()

    
    draw_bars(screen,arr)
    

    pygame.display.update()
    #clock.tick(60)

pygame.quit()