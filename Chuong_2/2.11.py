import cv2 as cv
import numpy as np

BLUE = (255, 0, 0)
center = 200, 100
axes = 100, 30
angle = 30
img = np.zeros((200, 500, 3), np.uint8)
cv.ellipse(img, center, axes, angle, 0, 360, BLUE, 2)
cv.imshow('RGB', img)

cv.waitKey(0)
cv.destroyAllWindows()