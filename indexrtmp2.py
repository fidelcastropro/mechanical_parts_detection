import cv2

url = "rtmp://13.233.196.222/live/camera1"
cap = cv2.VideoCapture(url)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    cv2.imshow("Live CCTV", frame)

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()



# import cv2
# import subprocess
# import numpy as np

# WIDTH = 1280
# HEIGHT = 720

# url = "rtmp://13.233.196.222:1935/live/camera1"

# cmd = [
#     "ffmpeg",
#     "-i", url,
#     "-f", "rawvideo",
#     "-pix_fmt", "bgr24",
#     "-"
# ]

# pipe = subprocess.Popen(cmd, stdout=subprocess.PIPE, bufsize=10**8)

# while True:
#     raw = pipe.stdout.read(WIDTH * HEIGHT * 3)

#     if len(raw) != WIDTH * HEIGHT * 3:
#         break

#     frame = np.frombuffer(raw, dtype=np.uint8).reshape((HEIGHT, WIDTH, 3))

#     cv2.imshow("Live CCTV", frame)

#     if cv2.waitKey(1) == 27:
#         break