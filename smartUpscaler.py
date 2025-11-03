import numpy as np
import cv2

def exportImg(img, filename="exported"):
    if "/" in filename:
        cv2.imwrite(filename, img)
    else:
        cv2.imwrite(f"/Users/test/Desktop/{filename}.png", img)

def upscale(img, ratio, edgeAppearance = 0.95, sharpnessDetail=100, highFreqDetail = 100):
    targetRes = (int(img.shape[1] * ratio), int(img.shape[0] * ratio))
    upscaled = cv2.resize(img, dsize=targetRes, interpolation=cv2.INTER_LINEAR)
    upscaled = cv2.cvtColor(upscaled, cv2.COLOR_BGR2HSV)
    kernel = np.array([
        [0, -1, 0],
        [-1, 5, -1],
        [0, -1, 0]
    ])
    upscaledforcanny = cv2.filter2D(upscaled, ddepth=-1, kernel=kernel)
    canny = cv2.Canny(upscaledforcanny, sharpnessDetail, sharpnessDetail+highFreqDetail, L2gradient=True)
    exportImg(canny, "canny")
    edgePixels = np.where(canny == 255)
    upscaled[edgePixels][:, 2] = np.array(upscaled[edgePixels][:, 2] * edgeAppearance, dtype=np.uint8)
    edited1 = upscaled[edgePixels]
    edited1[:, 2] = 0
    edited2 = upscaled[edgePixels]*edgeAppearance
    edited2[:, 0:2] = 0
    edited = edited1 + edited2
    upscaled[edgePixels] = edited
    upscaled = cv2.cvtColor(upscaled, cv2.COLOR_HSV2BGR)
    return upscaled

"""
def upscale(img, ratio, edgeAppearance = 0.95, sharpnessDetail=100, edgeThickness=180):
    targetRes = (int(img.shape[1] * ratio), int(img.shape[0] * ratio))
    canny = cv2.Canny(img, sharpnessDetail, 300)
    canny = cv2.resize(canny, dsize=targetRes, interpolation=cv2.INTER_LINEAR)
    #print(canny.shape)
    exportImg(canny, "canny")
    ret, canny = cv2.threshold(canny, edgeThickness, 255, cv2.THRESH_BINARY)
    #print(canny.shape)
    upscaled = cv2.resize(img, dsize=targetRes, interpolation=cv2.INTER_LINEAR)
    upscaled = cv2.cvtColor(upscaled, cv2.COLOR_BGR2HSV)
    #exportImg(canny, "canny")
    #exportImg(upscaled, "upscaled")
    edgePixels = np.where(canny == 255)
    #print(upscaled)
    #print(upscaled[edgePixels])
    upscaled[edgePixels][:, 2] = np.array(upscaled[edgePixels][:, 2] * edgeAppearance, dtype=np.uint8)
    edited1 = upscaled[edgePixels]
    edited1[:, 2] = 0
    edited2 = upscaled[edgePixels]*edgeAppearance
    edited2[:, 0:2] = 0
    edited = edited1 + edited2
    upscaled[edgePixels] = edited
    #upscaled[edgePixels] = np.array(upscaled[edgePixels][:,0:2] + upscaled[edgePixels][:,2]*edgeAppearance, dtype=np.uint8)
    #print(upscaled[edgePixels])
    #upscaled[edgePixels][:,2] = np.array(upscaled[edgePixels, 2] * edgeAppearance, dtype=np.uint8)
    #exportImg(upscaled[:,:,2], "valueChannel")
    upscaled = cv2.cvtColor(upscaled, cv2.COLOR_HSV2BGR)
    #exportImg(upscaled, "result")
    return upscaled
"""

p720 = (1280, 720)
p1080 = (1920, 1080)

img = cv2.imread("/Users/test/Desktop/vsCodeProjs/pythonFiles/upscalingAndStuffs/resources/IMG-9492.JPG")
#img = cv2.resize(img, dsize=p1080)
result = upscale(img, 2, 0.85, sharpnessDetail=200, highFreqDetail=100)
exportImg(result, "/Users/test/Desktop/vsCodeProjs/pythonFiles/upscalingAndStuffs/resources/result.png")