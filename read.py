import cv2
import matplotlib.pyplot as plt

video = cv2.VideoCapture("data/01__hugging_happy.mp4")
greens = []                                # empty list
while True:
    ok, frame = video.read()
    if not ok: break
    greens.append(frame[:, :, 1].mean())   # save each average
plt.plot(greens)                           # draw them
plt.savefig("graph.png")                   # save as picture