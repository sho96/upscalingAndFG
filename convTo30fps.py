import cv2
from tqdm import tqdm

quality = 15

cap = cv2.VideoCapture("/Users/test/Desktop/vsCodeProjs/pythonFiles/upscalingAndStuffs/resources/splatoon3TurfWar.mp4")
length = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = 30
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
writer = cv2.VideoWriter("/Users/test/Desktop/vsCodeProjs/pythonFiles/upscalingAndStuffs/resources/30fpsTurfWar.mp4", fourcc, fps, (width, height))


cap.set(1, 195*60)
for i in tqdm(range(20*60)):
    ret, frame = cap.read()
    ret, _ = cap.read()
    writer.write(frame)

writer.release()
cap.release()