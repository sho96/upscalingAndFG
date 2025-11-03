import cv2
import numpy as np

def stackoverflowMethod(img):
    blurred = cv2.GaussianBlur(img, (0,0), 3)
    return cv2.addWeighted(img, 1.5, blurred, -0.5, 0)

def upscale(img, ratio):
    linear = cv2.resize(img, dsize=(int(img.shape[1] * ratio), int(img.shape[0] * ratio)), interpolation=cv2.INTER_LINEAR)
    blurred = cv2.GaussianBlur(linear, (0,0), 4)
    return cv2.addWeighted(linear, 1.5, blurred, -0.5, 0)


ratio = 1.5

img = cv2.imread("/Users/test/Downloads/weaponShop.png")
#img = cv2.resize(img, dsize=(int(img.shape[1]/ratio), int(img.shape[0] / ratio)))


cv2.imshow("original", img)
"""cv2.imshow("linear", linear)
cv2.imshow("linear sharpened", linearsharpened)
cv2.imshow("cubic", cubic)
cv2.imshow("area", area)
cv2.imshow("upscaled", upscaled)
cv2.imshow("stackoverflow", stackoverflowMethod(linear))"""
cv2.imshow("upscaling method", upscale(img, ratio))
cv2.waitKey(0)
cv2.destroyAllWindows()