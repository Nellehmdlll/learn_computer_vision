#Transformee de Hough
#Detecter des lignes

import cv2
import numpy as np

img = cv2.imread("image7.webp")

#je convertie en gris
gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

#je detecte les contours
contours = cv2.Canny(gray,100,200)

lines= cv2.HoughLines(contours,1,np.pi/180,150)

for line in lines:
    rho,theta = line[0]
    a = np.cos(theta)
    b = np.sin(theta)
    x0 = a*rho
    y0 = b*rho

    x1 = int(x0 + 1000*(-b))
    y1 = int(y0 + 1000*(a))

    x2 = int(x0 + 1000*(-b))
    y2 = int(y0 + 1000*(a))

    img=cv2.line(img,(x1,y1),(x2,y2),(0,0,255),2)

cv2.imshow("Lines",img)
cv2.waitKey(0)
    
    