#bonne pipeline avec les 3 filtres: Détection de contours,convolution et filtre gaussien

import cv2

img = cv2.imread("img_for_good_pipeline.jpeg")

#je convertie en gris
gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

#je cree le filtre gaussien
filtered_img = cv2.GaussianBlur(gray,(5,5),0)

#je detecte les contours
contours = cv2.Canny(filtered_img,100,200)

#jaffiche
cv2.imshow("contours",contours)
cv2.waitKey(0)
cv2.destroyAllWindows()