import cv2
import numpy as np
from tqdm import tqdm

def upscale(img, targetRes):
    linear = cv2.resize(img, dsize=targetRes, interpolation=cv2.INTER_LANCZOS4)
    #blurred = cv2.GaussianBlur(linear, (0,0), 4)
    blurred = cv2.bilateralFilter(linear, 9, 75, 75)
    return cv2.addWeighted(linear, 1.5, blurred, -0.5, 0)

def luminanceUpscaling(img, targetRes):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    grayUpscaled = cv2.resize(gray, dsize=targetRes, interpolation=cv2.INTER_LINEAR)
    imgUpscaled = cv2.resize(img, dsize=targetRes, interpolation=cv2.INTER_LINEAR)
    canny = cv2.Canny(grayUpscaled, 10, 100)
    shifted = np.roll(imgUpscaled, -2, axis=0)
    shifted[-2:] = 0
    shifted = np.roll(shifted, -1, axis=1)
    shifted[:, -1:] = 0
    cannyMasked = cv2.bitwise_and(shifted, shifted, mask=canny)
    masked = cv2.bitwise_and(imgUpscaled, imgUpscaled, mask=cv2.bitwise_not(canny))
    result = cv2.add(masked, cannyMasked)
    return result


p720 = (1280, 720)
p1080 = (1920, 1080)
p1440 = (2560, 1440)
p2160 = (3840, 2160)

cap = cv2.VideoCapture("/Users/test/Desktop/vsCodeProjs/pythonFiles/upscalingAndStuffs/resources/extreme.mp4")
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = int(cap.get(cv2.CAP_PROP_FPS))

filepath = 'test.mp4'
#codec = cv2.VideoWriter_fourcc(*'mp4v')
codec = cv2.VideoWriter_fourcc(*"mp4v")
video = cv2.VideoWriter(filepath, codec, fps, p1080)

numOfFrames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

for i in tqdm(range(numOfFrames)):
    ret, frame = cap.read()
    upscaled = upscale(frame, p1080)
    video.write(upscaled)

video.release()