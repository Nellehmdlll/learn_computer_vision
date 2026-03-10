#La dilatation fait l'inverse de l"erosion

import cv2
import numpy as np

img = cv2.imread("image6.webp")

kernel = np.ones((5,5),np.uint8)
dilatation = cv2.dilate(img, kernel, iterations=1)
cv2.imwrite("dilatation.jpg", dilatation)
#cv2.imshow("image", img)
# cv2.imshow("dilatation", dilatation)
# cv2.waitKey(0)
# cv2.destroyAllWindows()
