#Utilisatioon de sobel
import cv2
#import os

# Chemin absolu vers l'image, basé sur l'emplacement de ce script
#image_path = os.path.join(os.path.dirname(__file__), "image4.jpg")
img = cv2.imread("image4.jpg")
sobelx = cv2.Sobel(img, cv2.CV_64F, 1, 0, ksize=5)
sobely = cv2.Sobel(img, cv2.CV_64F, 0, 1, ksize=5)

#jaffiche
cv2.imshow("image", img)
cv2.imshow("sobelx", sobelx)
cv2.imshow("sobely", sobely)
cv2.waitKey(0)
cv2.destroyAllWindows()


