import cv2
import os
from config import SEND_FOLDER

def capture_photo():
    camera = cv2.VideoCapture(0)
    if not camera.isOpened():
        print("camera not found")
    
    while True:
        success,frame = camera.read()
        if not success:
            print("failed to capture frame")
            break
        cv2.imshow("camera",frame)
        Key = cv2.waitKey(1) & 0xFF
        if Key == ord('c'):
          file_path = os.path.join(SEND_FOLDER, "Captured_photo.jpg")
          cv2.imwrite(file_path,frame)
          print("photo captured!")
          return file_path
          break
    camera.release()
if __name__ == "__main__":
    capture_photo()

cv2.destroyAllWindows()