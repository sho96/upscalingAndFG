import os
import cv2
import numpy as np
from numba import jit

def exportImg(img, filename="exported"):
    cv2.imwrite(f"/Users/test/Desktop/{filename}.png", img)

def adjust(img, alpha=1.0, beta=0.0):
    # 積和演算を行う。
    dst = alpha * img + beta
    # [0, 255] でクリップし、uint8 型にする。
    return np.clip(dst, 0, 255).astype(np.uint8)

def maybe(img, ratio):
    targetRes = (int(img.shape[1] * ratio), int(img.shape[0] * ratio))
    resized = cv2.resize(img, dsize=targetRes, interpolation=cv2.INTER_NEAREST)
    return cv2.bilateralFilter(resized, 5, 180, 180)

@jit(cache=True, parallel=True)
def upscale(img, ratio, sharpness=0.2, sharpnessDetail=100, sharpnessThickness=180,  edgeAppearance = 0.5, debug=False):
    targetRes = (int(img.shape[1] * ratio), int(img.shape[0] * ratio))
    canny = cv2.Canny(img, sharpnessDetail,300, L2gradient=True)
    resizedCanny = cv2.resize(canny, dsize=targetRes, interpolation=cv2.INTER_LINEAR)
    ret, thresh = cv2.threshold(resizedCanny, sharpnessThickness, 255, cv2.THRESH_BINARY)
    resized = cv2.resize(img, targetRes, interpolation=cv2.INTER_LINEAR)
    #resized = cv2.bilateralFilter(resized, 1,75,75)
    resizedforcanny = cv2.blur(resized, (9,9))
    #exportImg(resized, "resized")
    maskedcanny = cv2.bitwise_and(resizedforcanny, resizedforcanny, mask=thresh)
    maskedcanny = cv2.addWeighted(maskedcanny, 1-sharpness, np.zeros(maskedcanny.shape, dtype=maskedcanny.dtype), sharpness, 0)
    invThresh = cv2.bitwise_not(thresh)
    masked = cv2.bitwise_and(resized, resized, mask = invThresh)
    #if debug:
    #    exportImg(maskedcanny, "maskedcanny")
    applyingPixes = np.where(~(
        (maskedcanny[:, :, 0] == 0) &
        (maskedcanny[:,:,1] == 0) &
        (maskedcanny[:,:,2] == 0)
    ))
    result = np.zeros((targetRes[1], targetRes[0], 3))
    result[applyingPixes] = (maskedcanny[applyingPixes]*edgeAppearance + resized[applyingPixes]*(1-edgeAppearance))
    result += masked
    return result

directory = "/Users/test/Desktop/pics"

pathes = os.listdir(directory)
for path in pathes:
    img = cv2.imread(os.path.join(directory, path))
    result = upscale(img, ratio=1.5, sharpness=0.8, sharpnessDetail=100, sharpnessThickness=150, edgeAppearance=0.5, debug=True)
    cv2.imwrite(os.path.join("/Users/test/Desktop/result", path), result)