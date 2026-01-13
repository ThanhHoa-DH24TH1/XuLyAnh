import cv2 as cv
import numpy as np
CYAN=(255,255,0)
p0,p1=(100,50),(400,150)

def trackbar(x):
    x=max(1,x)
    img[:]=0 # Xóa ảnh cũ
    cv.line(img,p0,p1,CYAN,x)
    #cv.putText(img, f'thickness={x}', (10, 30), cv.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 1, cv.LINE_AA)
    
    cv.imshow('window',img)

img=np.zeros((200,600,3),np.uint8)
cv.line(img,p0,p1,CYAN,2)
cv.imshow('window',img)
cv.createTrackbar('thickness','window',2,100,trackbar)
cv.waitKey(0)
cv.destroyAllWindows()