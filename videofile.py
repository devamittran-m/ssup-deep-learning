import sys
import cv2
from torch_utils import transform_image,predict_image
# Function to extract frames
vidObj = cv2.VideoCapture(sys.argv[1])
success = 1
while success:
    # vidObj object calls read
    # function extract frames
    success, frame = vidObj.read()
    print(success)
    frameBytes = cv2.imencode('.jpg', frame)[1].tobytes()
    del frame
    tensor=transform_image(frameBytes)
    predict=predict_image(tensor)
    classes=["high","ideal","low"]
    data = {'prediction': predict.item(), 'class_name': 
classes[predict.item()]}
    print(data)
