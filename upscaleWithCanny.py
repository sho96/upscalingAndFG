import cv2

def exportImg(img, filename="exported"):
    cv2.imwrite(f"/Users/test/Desktop/{filename}.png", img) 

def resize(img, dsize, mode):
    return cv2.resize(img, dsize=dsize, interpolation=mode)
def threshold(img, threshold):
    return cv2.threshold(img, threshold, 255, type=cv2.THRESH_BINARY)[1]
def blur(img, strength):
    return cv2.blur(img, ksize=(strength, strength))
def mask(img, mask):
    return cv2.bitwise_and(img, img, mask=mask)
def gray(img):
    return cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
def upscale(img, targetRes, th1=100, th2=100):
    originalRes = (img.shape[1], img.shape[0])
    #targetRes = (3840, 2160)

    upscaled = resize(img, targetRes, cv2.INTER_LINEAR)
    bilateralFiltered = cv2.bilateralFilter(upscaled, 9, 75, 75)
    upscaledCanny = cv2.Canny(bilateralFiltered, th1, th2)
    #nonUpscaled = resize(img, targetRes, cv2.INTER_NEAREST)
    nonUpscaled = resize(img, targetRes, cv2.INTER_LINEAR)
    cannymasked = mask(nonUpscaled, upscaledCanny)
    masked = mask(upscaled, cv2.bitwise_not(upscaledCanny))
    result = masked + cannymasked
    exportImg(cannymasked, "cannymasked")
    cv2.threshold()
    """
    originalCanny = threshold(resize(upscaledCanny, originalRes, cv2.INTER_AREA), 50)
    originalMasked = mask(img, originalCanny)
    upscaledMaskedCanny = resize(originalMasked, targetRes, cv2.INTER_NEAREST)
    upscaledCannyMasked = mask(upscaledMaskedCanny, upscaledCanny)
    upscaledMasked = mask(upscaled, cv2.bitwise_not(upscaledCanny))
    result = upscaledMasked + upscaledCannyMasked

    exportImg(upscaledCanny, "canny")
    exportImg(upscaledMaskedCanny, "masked")
    exportImg(cv2.addWeighted(cv2.cvtColor(upscaledCanny, cv2.COLOR_GRAY2BGR), 0.5, upscaledMaskedCanny, 0.5, 0), "blended")
    """
    return result
img = cv2.imread("/Users/test/Desktop/frame.jpeg")
exportImg(upscale(img, (int(img.shape[1]*2), int(img.shape[0] * 2))))