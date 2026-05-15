from torch_utils import transform_image,predict_image
import sys
#filepath=sys.argv[1]
#with open(filepath, "rb") as image:
 # f = image.read()
 # b = bytearray(f)
import cv2
from PIL import Image
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 224)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 224)
cap.set(cv2.CAP_PROP_FPS, 15)
while True:
	ret, image = cap.read()
# convert opencv output from BGR to RGB
	image = image[:, :, [2, 1, 0]]
	imageBytes = cv2.imencode('.jpg', image)[1].tobytes()
	tensor = transform_image(imageBytes)
	prediction = predict_image(tensor)
	classes=['High','Ideal','Low']
	data = {'prediction': prediction.item(), 'class_name': 
classes[prediction.item()]}
	print(data)
