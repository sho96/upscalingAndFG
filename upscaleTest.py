import cv2
import numpy as np
import time

def exportImg(img, filename="exported"):
    cv2.imwrite(f"/Users/test/Desktop/{filename}.png", img) 

resolution = (3840, 2160)

img = cv2.imread("/Users/test/Downloads/nightCity.webp")

result = cv2.resize(img, dsize=resolution, interpolation=cv2.INTER_LINEAR_EXACT)
canny = cv2.Canny(img, 100, 100)
cannyInv = cv2.bitwise_not(canny)
cannymasked = cv2.bitwise_and(img, img, mask=canny)
#cannyresized = cv2.resize(cannymasked, dsize=resolution, interpolation=cv2.INTER_LINEAR_EXACT)
ret, cannyresized = cv2.threshold(cv2.resize(cannymasked, dsize=resolution, interpolation=cv2.INTER_LINEAR_EXACT), 50, 255, cv2.THRESH_BINARY)
gray = cv2.cvtColor(cannyresized, cv2.COLOR_BGR2GRAY)
#cannyInvresized = cv2.resize(cannyInv, dsize=resolution, interpolation=cv2.INTER_LINEAR_EXACT)
ret, cannyInvresized = cv2.threshold(cv2.resize(cannyInv, dsize=resolution, interpolation=cv2.INTER_LINEAR_EXACT), 50, 255, cv2.THRESH_BINARY)
resultmasked = cv2.bitwise_and(result, result, mask=cannyInvresized)

result = resultmasked + cannyresized

exportImg(result)
exportImg(canny, "canny")
exportImg(cannyInv, "cannyInv")
exportImg(cannyresized, "masked")
exportImg(resultmasked, "resultmasked")