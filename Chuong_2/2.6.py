import cv2 as cv
import numpy as np
BLUE=(255,0,0)
p0,p1=(100,30),(400,90)
def mouse(event,x,y,flags,param):
    if flags==1:
        p1=x,y 
        img[:]=0
        #cv.setWindowTitle('window',f'p1=({x}, {y})')
        cv.putText(img, f'p1=({x}, {y})', (10, 20), cv.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1, cv.LINE_AA)
        cv.line(img,p0,p1,BLUE,10)
        cv.imshow('window',img)

img=np.zeros((100,500,3),np.uint8)
cv.line(img,p0,p1,BLUE,10)
cv.imshow('window',img)
cv.setMouseCallback('window',mouse)

cv.waitKey(0)
cv.destroyAllWindows()