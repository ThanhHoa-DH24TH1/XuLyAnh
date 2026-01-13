import cv2 as cv
import numpy as np
RED=(0,0,255)
GREEN=(0,255,0)
BLUE=(255,0,0)
CYAN=(255,255,0)
MAGENTA=(255,0,255)
YELLOW=(0,255,255)
WHITE=(255,255,255)
colors=(RED,GREEN,BLUE,CYAN,MAGENTA,YELLOW,WHITE)
p0,p1=(100,50),(400,150)

def trackbar(x):
    color=colors[x]
    img[:]=0
    cv.putText(img, f'color={color}', (10, 30), cv.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 1, cv.LINE_AA)
    
    cv.line(img,p0,p1,color,10)
    cv.imshow('window',img)

img=np.zeros((200,600,3),np.uint8)
cv.line(img,p0,p1,RED,10,cv.LINE_AA)
cv.imshow('window',img)
cv.createTrackbar('color','window',0,6,trackbar)
cv.waitKey(0)
cv.destroyAllWindows()