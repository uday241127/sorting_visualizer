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
        return None,False

    if j>=n-1-i:
        j=0
        i+=1
        return None,True
    
    compare=(j,j+1)
    if arr[j]>arr[j+1]:
        arr[j+1],arr[j]=arr[j],arr[j+1]
    j+=1
    return compare,False

def random_gen():
    arr=np.random.randint(1,400,n)
    return arr

def draw_bars(screen,arr,k,highlighted=None):
    highlighted=highlighted or set()
    screen.fill((0,0,0))
    x=0
    for idx in range(0,n-k):
        color=(255,100,100)
        if idx in highlighted:
            color=(0,255,0)
        pygame.draw.rect(screen,color,(x,h-arr[idx],w/(2*n),arr[idx]))
        x=x+2*(w/(2*n))

    for idx in range(n-k,n):
        pygame.draw.rect(screen,(0,0,255),(x,h-arr[idx],w/(2*n),arr[idx]))
        x=x+2*(w/(2*n))

    pygame.display.update()

arr=random_gen()
highlighted=set()
frame_count=0
step_inc=3
k=0
while run:
    
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_r:
                arr=random_gen()
                is_sorted=False
                i=0
                j=0
                k=0

    if not is_sorted:
        frame_count+=1
        if frame_count>=step_inc:
            frame_count=0
            result,done=step(arr)
            if result!=None:
                highlighted=set(result)
            if done:
                k+=1
    if is_sorted:
        k+=1
        run=False
    draw_bars(screen,arr,k,highlighted)
    if is_sorted:
        pygame.time.delay(2000)
    clock.tick(60)

pygame.quit()