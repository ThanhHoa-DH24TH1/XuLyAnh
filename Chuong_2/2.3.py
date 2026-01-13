import cv2 as cv
import numpy as np
p0,p1,p2 =(10,10),(300,90),(400,10)
img = np.zeros((100, 500, 3), np.uint8)
cv.line(img, p0, p1, (255,0,0), 5)
cv.line(img, p1, p2, (255,255,0), 10)
cv.line(img, p0, p2, (0,0,255), 15)
cv.imshow('RGB', img)
gray_img = np.zeros((100,500), np.uint8)
cv.line(gray_img, p0, p1, 255, 5)
cv.line(gray_img, p1, p2, 100, 10)
cv.imshow('Gray', gray_img)

cv.waitKey(0)
cv.destroyAllWindows()