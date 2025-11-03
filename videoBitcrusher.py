import cv2
import numpy as np

def bitcrushColor(img, r=7, g=7, b=3):
    result = np.zeros(img.shape, dtype=np.uint8)
    result[:,:,0] = ((b/255)*img[:,:,0]).round() * (255/b)
    result[:,:,1] = ((g/255)*img[:,:,1]).round() * (255/g)
    result[:,:,2] = ((r/255)*img[:,:,2]).round() * (255/r)
    return result
def bitcrush(img, res, outputResolution = None, r=7, g=7, b=3):
    resized = cv2.resize(img, dsize=res)
    result = bitcrushColor(resized, r, g, b)
    if outputResolution != None:
        return cv2.resize(result, dsize=outputResolution, interpolation=cv2.INTER_NEAREST)
    return result

ratio16to9 = (16*20, 9*20)
nesRes = (240, 256)
p720 = (1280, 720)
p1080 = (1920, 1080)
p1440 = (2560, 1440)
path = "/Users/test/Desktop/vsCodeProjs/pythonFiles/imgProcessing/resources/スプラ歴7年のキャラコンがエグい【Splatoon2】 (1).mp4"
cap = cv2.VideoCapture(path)
while True:
    ret, frame = cap.read()
    if not ret:
        break
    edited = bitcrush(frame[:,200:-200], nesRes, outputResolution=(256*3, 240*3))
    cv2.namedWindow("frame", cv2.WINDOW_NORMAL)
    cv2.imshow("frame", edited)
    if cv2.waitKey(1) == ord("q"):
        break
cv2.destroyAllWindows()
cap.release()
