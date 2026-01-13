import cv2 as cv
from matplotlib import colors
import numpy as np
from draw import *

font = cv.FONT_HERSHEY_SIMPLEX
def change_color(x):
    global font
    d = cv.getTrackbarPos('thickness', 'window')
    i = cv.getTrackbarPos('color', 'window')
    color = colors[i]
    img[:] = 0
    cv.putText(img,'OpenCV', (10,100), font, 4, color, d, cv.LINE_AA)
    cv.imshow('window', img)
    

img = np.zeros((200, 500, 3), np.uint8)
cv.putText(img,'OpenCV', (10,100), font, 4, (0,0,255), 2, cv.LINE_AA)
cv.imshow('window', img)

cv.createTrackbar('color','window',0,6,change_color)
cv.createTrackbar('thickness','window',0,10,change_color)

cv.waitKey(0)
cv.destroyAllWindows()