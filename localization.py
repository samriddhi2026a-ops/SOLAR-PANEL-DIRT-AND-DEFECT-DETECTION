import cv2

# IMAGE PATH
img = cv2.imread(
    r"C:\Users\hp\Desktop\MDP\dirt\dirt4.jpg"
)

img = cv2.resize(img, (800, 600))

# GRAYSCALE
gray = cv2.cvtColor(
    img,
    cv2.COLOR_BGR2GRAY
)

# BINARY IMAGE
_, thresh = cv2.threshold(
    gray,
    180,
    255,
    cv2.THRESH_BINARY
)

# MORPHOLOGY
kernel = cv2.getStructuringElement(
    cv2.MORPH_RECT,
    (35,35)
)

thresh = cv2.morphologyEx(
    thresh,
    cv2.MORPH_CLOSE,
    kernel
)

# FIND CONTOURS
contours, _ = cv2.findContours(
    thresh,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE
)

largest_contour = None
largest_area = 0

for c in contours:

    area = cv2.contourArea(c)

    if area > largest_area:
        largest_area = area
        largest_contour = c

print("Largest Area =", largest_area)

# CLEAN FILTER
if largest_area > 50000:

    print("PANEL CLEAN")

else:

    print("DIRT DETECTED")

    if largest_contour is not None:

        x, y, w, h = cv2.boundingRect(
            largest_contour
        )

        padding = 20

        x = max(0, x-padding)
        y = max(0, y-padding)

        w = w + 2*padding
        h = h + 2*padding

        cv2.rectangle(
            img,
            (x,y),
            (x+w,y+h),
            (0,255,0),
            3
        )

        center_x = x + w/2

        width = img.shape[1]

        if center_x < width/3:
            location = "LEFT"

        elif center_x < 2*width/3:
            location = "CENTER"

        else:
            location = "RIGHT"

        print("LOCATION:", location)

        cv2.putText(
            img,
            location,
            (x, y-10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0,255,0),
            2
        )

cv2.imshow(
    "Black & White",
    thresh
)

cv2.imshow(
    "Detection",
    img
)

cv2.waitKey(0)
cv2.destroyAllWindows()