import cv2
import numpy as np

def conv(img, mode):
    return cv2.cvtColor(img, mode)

def show(img, winname="result", waitkey=0):
    cv2.imshow(winname, img)
    cv2.waitKey(waitkey)

def calc(img, vecField):
    result = np.zeros(img.shape, dtype=np.uint8)
    h, w = img.shape[:2]
    for y in range(h):
        for x in range(w):
            movex, movey = vecField[y, x]/2
            xcoord, ycoord = int(x - movex), int(y - movey)
            if xcoord < 0 or ycoord < 0 or xcoord >= w or ycoord >= h:
                continue
            result[y, x] = img[ycoord, xcoord]
            """
            movex, movey = vecField[y, x]/2
            xcoord, ycoord = int(x + movex), int(y + movey)
            if xcoord >= w or ycoord >= h:
                continue
            result[ycoord, xcoord] = img[y, x]"""
    return result

def calcfast(img, vectorField, ratio=2):
    shape = vectorField.shape
    mapx_base, mapy_base = np.meshgrid(np.arange(shape[1]), np.arange(shape[0]))
    mapx = mapx_base - vectorField[:,:,0]*ratio
    mapy = mapy_base - vectorField[:,:,1]*ratio
    
    return cv2.remap(img, mapx.astype(np.float32), mapy.astype(np.float32), cv2.INTER_NEAREST)

def generateFrames(frame1, vecField, numOfFrames):
    results = []
    for i in range(numOfFrames):
        ratio = (i+1)/(numOfFrames+1)
        results.append(calcfast(frame1, vecField, ratio))
    return results

import cv2
from tqdm import tqdm

quality = 15

cap = cv2.VideoCapture("/Users/test/Desktop/vsCodeProjs/pythonFiles/upscalingAndStuffs/resources/30fpsTurfWar.mp4")
length = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = 60
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
writer = cv2.VideoWriter("/Users/test/Desktop/vsCodeProjs/pythonFiles/upscalingAndStuffs/resources/turfWar.mp4", fourcc, fps, (width, height))

ret, prevFrame = cap.read()

for i in tqdm(range(600)):
    ret, frame = cap.read()
    if not ret: 
        break
    img1g = conv(prevFrame, cv2.COLOR_BGR2GRAY)
    img2g = conv(frame, cv2.COLOR_BGR2GRAY)
    flow = cv2.calcOpticalFlowFarneback(img1g, img2g, None, 0.5, 3, quality, 3, 5, 1.2, 0)
    magnitude, angle = cv2.cartToPolar(flow[..., 0], flow[..., 1])
    vectorField = np.zeros((angle.shape[0], angle.shape[1], 2))
    vectorField[:,:,0] = np.cos(angle) * magnitude
    vectorField[:,:,1] = np.sin(angle) * magnitude
    results = generateFrames(prevFrame, vectorField, numOfFrames=1)
    writer.write(prevFrame)
    for result in results:
        writer.write(result)
    prevFrame = frame

writer.release()
cap.release()