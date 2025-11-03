import cv2
import numpy as np

def edges(img, targetResolution):
    #print(img, targetResolution)
    resized = cv2.resize(img, dsize=targetResolution, interpolation=cv2.INTER_LINEAR)
    canny = cv2.Canny(resized, 75, 300)
    shifted = np.roll(resized, -2, axis=0)
    shifted[-2:] = 0
    shifted = np.roll(shifted, -1, axis=1)
    shifted[:, -1:] = 0
    maskedcanny = cv2.bitwise_and(shifted, shifted, mask=canny)
    masked = cv2.bitwise_and(resized, resized, mask=cv2.bitwise_not(canny))
    result = masked + maskedcanny
    return result

if __name__ == "__main__":
    from multiprocessing import Pool
    import os

    p1080 = (1920, 1080)
    cores = os.cpu_count()
    cap = cv2.VideoCapture("/Users/test/Desktop/vsCodeProjs/pythonFiles/upscalingAndStuffs/resources/splatoon3TurfWar.mp4")
    cap.set(1, 2000)
    with Pool(processes=cores) as p:
        while True:
            frames = [(cap.read()[1], p1080) for _ in range(cores)]
            result = p.starmap(edges, frames)
            for frame in result:
                cv2.imshow("output", frame)
                cv2.waitKey(1)
            if cv2.waitKey(1) == ord("q"):
                break