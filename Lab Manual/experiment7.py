
import cv2
import time

# Read the captured video
video = cv2.VideoCapture(
    "C:/Users/gouth/Desktop/Lab Manual/sample.mp4"
)

# Check video
if not video.isOpened():
    print("Video not found")
else:

    # Get original FPS
    fps = video.get(cv2.CAP_PROP_FPS)

    if fps <= 0:
        fps = 25

    print("Original FPS:", fps)

    # Display normal motion
    while True:
        ret, frame = video.read()

        if not ret:
            break

        cv2.imshow("Normal Motion", frame)

        if cv2.waitKey(max(1, int(1000/fps))) & 0xFF == ord('q'):
            break

    # Restart video
    video.set(cv2.CAP_PROP_POS_FRAMES, 0)

    # Display slow motion
    while True:
        ret, frame = video.read()

        if not ret:
            break

        cv2.imshow("Slow Motion", frame)

        if cv2.waitKey(max(1, int(2000/fps))) & 0xFF == ord('q'):
            break

    # Restart video
    video.set(cv2.CAP_PROP_POS_FRAMES, 0)

    # Display fast motion
    while True:
        ret, frame = video.read()

        if not ret:
            break

        cv2.imshow("Fast Motion", frame)

        if cv2.waitKey(max(1, int(500/fps))) & 0xFF == ord('q'):
            break

    # Release video
    video.release()

    # Close windows
    cv2.destroyAllWindows()
