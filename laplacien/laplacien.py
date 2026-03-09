#Apprendre Laplacien
import cv2
img = cv2.imread("image5.jpg")
laplacien = cv2.Laplacian(img, cv2.CV_64F)
cv2.imshow("image", img)
cv2.imshow("laplacien", laplacien)
cv2.waitKey(0)
cv2.destroyAllWindows()

#Laplacien amplifie énormément le bruit
