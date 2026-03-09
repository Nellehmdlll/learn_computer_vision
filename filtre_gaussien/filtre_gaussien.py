import cv2
import numpy as np

img = cv2.imread("image2.jpg")

#je cree le filtre gaussien
filtered_img = cv2.GaussianBlur(img,(15,15),0)

#jaffiche
cv2.imshow("filtered image",filtered_img)
cv2.waitKey(0)
cv2.destroyAllWindows()