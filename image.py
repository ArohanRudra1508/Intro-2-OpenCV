#Arithmatic operations on images
import cv2
import numpy as np
img1 = cv2.imread("luffy.jpg")
img2 = cv2.imread("pika.jpg")
img3 = cv2.imread("everest.jpg")
img4 = cv2.imread("tuwaiq.jpg")

#Resizing the images
resize = cv2.resize(img1, (736, 775))
resize2 = cv2.resize(img3, (736, 775))
resize3 = cv2.resize(img4, (736, 775))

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

cv2.imshow("Mount Everest", img3)

cv2.waitKey(0)
cv2.destroyAllWindows()

cv2.imshow("Mount Everest - Resized", resize2)

cv2.waitKey(0)
cv2.destroyAllWindows()

cv2.imshow("Tuwaiq Cliffs", img4)

cv2.waitKey(0)
cv2.destroyAllWindows()

cv2.imshow("Tuwaiq Cliffs - Resized", resize3)

cv2.waitKey(0)
cv2.destroyAllWindows()

weightedsum2 = cv2.addWeighted(resize2, 0.5, resize3, 0.4, 0)
cv2.imshow("Weighted Sum 2", weightedsum2)
cv2.waitKey(0)
cv2.destroyAllWindows()

sub2 = cv2.subtract(resize3, resize2)
cv2.imshow("Subtract 2", sub2)
cv2.waitKey(0)
cv2.destroyAllWindows()

img = cv2.imread("luffy.jpg", 1)
kernel = np.ones((20, 20), np.uint8) #Kernel is used for erosion as an input.
img = cv2.erode(img, kernel)
cv2.imshow("Eroded", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

img = cv2.imread("luffy.jpg", 1)
cv2.imshow("Original", img)
cv2.waitKey(0)
gaussion = cv2.GaussianBlur(img, (7, 7), 0)
cv2.imshow("Blurred", gaussion)
cv2.waitKey(0)
cv2.destroyAllWindows() #This is the most common blur where we use it to make a sharp image into a smooth image.

#Median blur replaces each pixel with the median value of neighbouring pixel.
median = cv2.medianBlur(img, 7)
cv2.imshow("Median Blur", median)
cv2.waitKey(0)
cv2.destroyAllWindows()

img = cv2.imread("luffy.jpg", 1)
cv2.imshow("Original", img)
cv2.waitKey(0)
bil = cv2.bilateralFilter(img, 9, 75, 75)
cv2.imshow("Bilateral Blur", bil)
cv2.waitKey(0)
cv2.destroyAllWindows()
