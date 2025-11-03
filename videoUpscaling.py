import cv2

def upscale(img, ratio):
    linear = cv2.resize(img, dsize=(int(img.shape[1] * ratio), int(img.shape[0] * ratio)), interpolation=cv2.INTER_LINEAR)
    blurred = cv2.GaussianBlur(linear, (0,0), 4)
    return cv2.addWeighted(linear, 1.5, blurred, -0.5, 0)

def upscale(img, ratio):
    return cv2.resize(img, dsize=(int(img.shape[1] * ratio), int(img.shape[0] * ratio)), interpolation=cv2.INTER_LINEAR)

def upscale1(img, targetRes):
    resized = cv2.resize(img, dsize=targetRes, interpolation=cv2.INTER_LINEAR)
    filtered = cv2.blur(resized, (3, 3))
    diff = cv2.subtract(resized, filtered)
    #diff = cv2.subtract(filtered, resized)
    return cv2.add(resized, diff*3)

def upscale2(img, targetRes):
    linear = cv2.resize(img, dsize=targetRes, interpolation=cv2.INTER_LANCZOS4)
    #blurred = cv2.GaussianBlur(linear, (0,0), 4)
    blurred = cv2.bilateralFilter(linear, 9, 75, 75)
    return cv2.addWeighted(linear, 1.5, blurred, -0.5, 0)

p480 = (854, 480)
p720=(1280, 720)
p1080=(1920, 1080)
p1440=(2560, 1440)

video = cv2.VideoCapture("/Users/test/Desktop/vsCodeProjs/pythonFiles/upscalingAndStuffs/resources/-vs-2-Splatoon-2-Final-Boss-and-Ending-Octo-Expansion-vidiget-dot-com-84972.mp4")
video.set(1, 18700)
video.set(1, 18900)
while True:
    ret, frame = video.read()
    video.read()
    if not ret:
        break
    frame = cv2.resize(frame, dsize=p720)
    #cv2.imshow("original", frame)
    cv2.imshow("result1", upscale1(frame, p1080))
    #cv2.imshow("result2", upscale2(frame, p1080))
    if cv2.waitKey(1) == ord("q"):
        break
print("ended")
video.release()
cv2.destroyAllWindows()