#Apprendre Computer Vision

#Convolution

import cv2
import numpy as np

img=cv2.imread("image1.jpg")

#je cree le kernel
kernel = np.ones((3,3),np.float32)/9

#je cree le filtre
filtered_img = cv2.filter2D(img,-1,kernel)

#jaffiche
cv2.imshow("filtered image",filtered_img)
cv2.waitKey(0)
cv2.destroyAllWindows()
