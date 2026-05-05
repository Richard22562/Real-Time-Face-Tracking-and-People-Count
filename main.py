import cv2
import random   
face_cascade=cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
capture=cv2.VideoCapture(0)
if not capture.isOpened():
    print("Error: Could not open the camera")
    exit()

colors=[
    (255,0,0),
    (0,255,0),
    (0,0,255),
    (255,255,0),
    (255,0,255),
    (0,255,255),
    (128,0,128),
    (255,165,0),
]
while True:
    ret,frame=capture.read()
    if not ret:
        print("Error: Failed to capture image")
        break
    gray=cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    face=face_cascade.detectMultiScale(gray,scaleFactor=1.1,minNeighbors=5,minSize=(30,30))
    for i,(x,y,w,h) in enumerate(face):
        color = (random.randint(0,255), random.randint(0,255), random.randint(0,255))
        cv2.rectangle(frame,(x,y),(x+w,y+h),color,2)
        label=f"Face {i+1}"
        font=cv2.FONT_HERSHEY_SIMPLEX
        cv2.putText(frame,label, (x,y-10), font, 0.7, color, 2, cv2.LINE_AA)
    font=cv2.FONT_HERSHEY_SIMPLEX
    cv2.putText(frame,f"Count: {len(face)}",(10,30),font, 1, (255,0,0), 2, cv2.LINE_AA)
    cv2.imshow("Face Tracking and Counting", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
            break
capture.release()
cv2.destroyAllWindows()