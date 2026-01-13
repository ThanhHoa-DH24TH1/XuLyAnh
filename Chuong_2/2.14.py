import cv2 as cv
from matplotlib import colors
import numpy as np
from draw import *
pts=[]

def draw(x):
    i=cv.getTrackbarPos('color','window')
    color = colors[i]
    d=cv.getTrackbarPos('thickness','window')
    if d==0:
        img[:]=img0
        cv.fillPoly(img,np.array([pts]),color)
    else:
        img[:]=img0
        cv.polylines(img,np.array([pts]),True,color,d)
    
    
    cv.imshow('window',img)
    text=f'color={color},thickness={d}'
    cv.setWindowTitle('window',text)

def mouse(event,x,y,flags,param):
    if event==cv.EVENT_LBUTTONDOWN:
        pts.append((x,y))
        draw(0)
cv.setMouseCallback('window',mouse)
cv.createTrackbar('color','window',0,6,draw)
cv.createTrackbar('thickness','window',2,10,draw)
draw(0)
cv.waitKey(0)
cv.destroyAllWindows()