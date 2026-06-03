#Arithmatic operations on images
import cv2
import numpy as np
img1 = cv2.imread("luffy.jpg")
img2 = cv2.imread("pika.jpg")

#Resizing the images
resize = cv2.resize(img1, (736, 775))

cv2.imshow("Luffy", img1)

cv2.waitKey(0)
cv2.destroyAllWindows()

cv2.imshow("Luffy - Resized", resize)

cv2.waitKey(0)
cv2.destroyAllWindows()

cv2.imshow("Pikachu", img2)

cv2.waitKey(0)
cv2.destroyAllWindows()

weightedsum = cv2.addWeighted(resize, 0.5, img2, 0.4, 0)
cv2.imshow("Weighted Sum", weightedsum)
cv2.waitKey(0)
cv2.destroyAllWindows()

sub = cv2.subtract(img2, resize)
cv2.imshow("Subtract", sub)
cv2.waitKey(0)
cv2.destroyAllWindows()
