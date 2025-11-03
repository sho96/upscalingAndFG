from pydoc import ispackage
import time
import cv2
import numpy as np

def filter(img):
    clearimg = cv2.bilateralFilter(img, 5, 180, 180)
    cv2.imshow("cleared", clearimg)
    edges = cv2.Canny(clearimg, 10, 300)
    #print(np.max(edges))
    blackIndexes = np.where(edges == 255)
    clearimg[blackIndexes] = np.array([0,0,0])
    return clearimg
    
def maybe(img, ratio):
    targetRes = (int(img.shape[1] * ratio), int(img.shape[0] * ratio))
    resized = cv2.resize(img, dsize=targetRes, interpolation=cv2.INTER_NEAREST)
    kernel4 = np.array([
        [0,-1,-1,0],
        [-1,2.25,2.25,-1],
        [-1,2.25,2.25,-1],
        [0,-1,-1,0],
    ])
    return cv2.filter2D(resized, ddepth = -1, kernel = kernel4)
    return cv2.bilateralFilter(resized, 5, 180, 180)

def maybe(img, ratio):
    targetRes = (int(img.shape[1] * ratio), int(img.shape[0] * ratio))
    resized = cv2.resize(img, dsize=targetRes, interpolation=cv2.INTER_CUBIC)
    kernel5 = np.array([
        [0,0,-1,0,0],
        [0,-1,-1,-1,0],
        [-1,-1,13,-1,-1],
        [0,-1,-1,-1,0],
        [0,0,-1,0,0],
    ])
    kernel4 = np.array([
        [0,-1,-1,0],
        [-1,2.25,2.25,-1],
        [-1,2.25,2.25,-1],
        [0,-1,-1,0],
    ])
    kernel3 = np.array([
        [0,-1,0],
        [-1,5,-1],
        [0,-1,0],
    ])
    return cv2.filter2D(resized, ddepth = -1, kernel = kernel3)

def sharpenImg(img):
    kernel = np.array([
        [0,0,-1,0,0],
        [0,-1,-1,-1,0],
        [-1,-1,13,-1,-1],
        [0,-1,-1,-1,0],
        [0,0,-1,0,0],
    ])
    return cv2.filter2D(img, ddepth = -1, kernel = kernel)

def shiftImg(img, amountx, amounty):
    rolled = np.roll(img, -amounty, axis = 0)
    rolled[-amounty:] = 0
    rolled = np.roll(rolled, -amountx, axis = 1)
    rolled[:, -amountx:] = 0
    return rolled

def edges(img, ratio, edgeAppearance = 1):
    targetRes = (int(img.shape[1] * ratio), int(img.shape[0] * ratio))
    resized = cv2.resize(img, dsize=targetRes, interpolation=cv2.INTER_LINEAR)
    shifted = shiftImg(resized, 1, 1)
    canny = cv2.Canny(shifted, 75, 300)
    bgrcanny = cv2.cvtColor(canny, cv2.COLOR_GRAY2BGR)
    #maskedcanny = cv2.bitwise_and(resized, resized, mask=canny)*edgeAppearance
    maskedcanny = np.bitwise_and(bgrcanny, resized) * edgeAppearance
    masked = np.bitwise_and(np.bitwise_not(bgrcanny), resized)
    result = masked + maskedcanny
    return result/255


"""
img = cv2.imread("/Users/test/Desktop/vsCodeProjs/pythonFiles/upscalingAndStuffs/attachments/IMG-9491.JPG")
cv2.imshow("filtered", filter(img))
cv2.waitKey(0)
"""


#cap = cv2.VideoCapture("/Users/test/Desktop/vsCodeProjs/pythonFiles/upscalingAndStuffs/resources/スプラ歴7年のキャラコンがエグい【Splatoon2】 (1).mp4")
cap = cv2.VideoCapture("/Users/test/Desktop/vsCodeProjs/pythonFiles/upscalingAndStuffs/resources/-vs-2-Splatoon-2-Final-Boss-and-Ending-Octo-Expansion-vidiget-dot-com-84972.mp4")
#cap = cv2.VideoCapture("/Users/test/Desktop/vsCodeProjs/pythonFiles/upscalingAndStuffs/resources/videoplayback.mp4")
#cap = cv2.VideoCapture("/Users/test/Desktop/vsCodeProjs/pythonFiles/upscalingAndStuffs/resources/splatoon3TurfWar.mp4")
#cap.set(1, 18800)
cap.set(1, 20000)
#cap.set(1, 23300)
#cap = cv2.VideoCapture(0)
while True:
    ret, frame = cap.read()
    #frame = cv2.resize(frame, dsize=(1280, 720))
    if ret:
        filtered = edges(frame, 1.5)
        cv2.imshow("oiginal", frame)
        cv2.imshow("filtered", filtered)
        code = cv2.waitKey(1)
        if ord('q') == code:
            break
        if ord("a") == code:
            time.sleep(2)