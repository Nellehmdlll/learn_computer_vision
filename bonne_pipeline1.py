#bonne pipeline avec les 3 filtres: Détection de contours,convolution et filtre gaussien
#Je vais utiliser sobel pour detecter les contours dans cette pipeline

import cv2

img = cv2.imread("img_for_good_pipeline.jpeg")

#je convertie en gris
gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

#je cree le filtre gaussien
filtered_img = cv2.GaussianBlur(gray,(5,5),0)

### ------------------ Je voulais utiiliser Sobel mais comme jutilise canny pas besoin puisque canny integre sobel ------------------ ###


#Jutilise Sobel pour calculer le gradient
# sobelx = cv2.Sobel(filtered_img, cv2.CV_64F, 1, 0, ksize=5)
# sobely = cv2.Sobel(filtered_img, cv2.CV_64F, 0, 1, ksize=5)

# #Jecombine les gradients pour avoir l'image finale
# sobel = cv2.addWeighted(sobelx, 0.5, sobely, 0.5, 0)

# # Canny s'attend à recevoir une image au format 8 bits (CV_8U)
# # On convertit donc le résultat de Sobel (qui est en 64F) en 8 bits absolu
# sobel_8u = cv2.convertScaleAbs(sobel)

#je detecte les contours
contours = cv2.Canny(filtered_img,100,200)

#jaffiche
cv2.imshow("contours",contours)
cv2.waitKey(0)
cv2.destroyAllWindows()