import cv2
import numpy as np

img = cv2.imread(
    r"C:\Users\hp\Desktop\MDP\clean\clean8.jpg"
)

img = cv2.resize(img, (900,600))

gray = cv2.cvtColor(
    img,
    cv2.COLOR_BGR2GRAY
)

# Bright dirt detect
_, thresh = cv2.threshold(
    gray,
    180,
    255,
    cv2.THRESH_BINARY
)

height, width = thresh.shape

left = thresh[:, :width//3]
center = thresh[:, width//3:2*width//3]
right = thresh[:, 2*width//3:]

left_pixels = np.sum(left == 255)
center_pixels = np.sum(center == 255)
right_pixels = np.sum(right == 255)

print("LEFT:", left_pixels)
print("CENTER:", center_pixels)
print("RIGHT:", right_pixels)

zone = max(
    [
        ("LEFT", left_pixels),
        ("CENTER", center_pixels),
        ("RIGHT", right_pixels)
    ],
    key=lambda x: x[1]
)[0]
print("\nCLEANING REQUIRED AT :", zone)

cv2.imshow("Binary", thresh)
cv2.imshow("Image", img)
if max(left_pixels, center_pixels, right_pixels) < 1.5 * min(
    left_pixels, center_pixels, right_pixels
):
    print("CLEANING REQUIRED : FULL PANEL")
cv2.waitKey(0)
cv2.destroyAllWindows()