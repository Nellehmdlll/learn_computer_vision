#Apprendre Computer Vision

#Detection de contours

import cv2
#Lire l'image
img=cv2.imread("image.jpg")

#convertir l'image en gris
img_gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

#Detection et affichage des contours
img_edges=cv2.Canny(img_gray,100,200)

#Afficher l'image
cv2.imshow("image",img_edges)


cv2.waitKey(0)
cv2.destroyAllWindows()