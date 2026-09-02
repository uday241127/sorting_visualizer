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

i=0
j=0
is_sorted=False

def step(arr):
    global i,j,is_sorted
    
    if i>=n-1:
        is_sorted=True
        return None

    if j>=n-1-i:
        j=0
        i+=1
        return None
    
    compare=(j,j+1)
    if arr[j]>arr[j+1]:
        arr[j+1],arr[j]=arr[j],arr[j+1]
    j+=1
    return compare

def random_gen():
    arr=np.random.randint(1,400,n)
    return arr

def draw_bars(screen,arr,highlighted=None):
    highlighted=highlighted or set()
    screen.fill((0,0,0))
    x=0
    for i in range(0,n):
        color=(255,100,100)
        if i in highlighted:
            color=(0,255,0)
        pygame.draw.rect(screen,color,(x,h-arr[i],w/(2*n),arr[i]))
        x=x+2*(w/(2*n))
    pygame.display.update()

arr=random_gen()
highlighted=set()
frame_count=0
step_inc=3

while run:
    
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_r:
                arr=random_gen()

    if not is_sorted:
        frame_count+=1
        if frame_count>=step_inc:
            frame_count=0
            result=step(arr)
            if result!=None:
                highlighted=set(result)

    draw_bars(screen,arr,highlighted)
    clock.tick(60)

pygame.quit()