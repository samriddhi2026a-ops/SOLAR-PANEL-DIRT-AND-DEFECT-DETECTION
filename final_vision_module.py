import tensorflow as tf
import numpy as np
import cv2
from tensorflow.keras.preprocessing import image

# Load trained model
model = tf.keras.models.load_model(
    r"C:\Users\hp\Desktop\MDP\solar_panel_model.keras"
)

# Input image
file_name = input("Enter image name: ")

img_path = rf"C:\Users\hp\Desktop\MDP\{file_name}"

# Prediction
img = image.load_img(
    img_path,
    target_size=(224,224)
)

img_array = image.img_to_array(img)
img_array = np.expand_dims(img_array, axis=0)

prediction = model.predict(img_array)

classes = ["clean", "defect", "dirt"]

result = classes[np.argmax(prediction)]

print("\nRESULT :", result.upper())

# CLEAN
if result == "clean":

    print("ACTION : NO CLEANING REQUIRED")

    img_cv = cv2.imread(img_path)

    img_cv = cv2.resize(img_cv,(800,600))

    cv2.imshow("Clean Panel", img_cv)

    cv2.waitKey(0)

    cv2.destroyAllWindows()

# DIRT
elif result == "dirt":

    print("ACTION : START CLEANING")

    print("LOCATION : FULL PANEL")

    img_cv = cv2.imread(img_path)

    img_cv = cv2.resize(img_cv,(800,600))

    cv2.imshow("Dirty Panel", img_cv)

    cv2.waitKey(0)

    cv2.destroyAllWindows()

# DEFECT
elif result == "defect":

    print("ACTION : MAINTENANCE REQUIRED")

    img_cv = cv2.imread(img_path)

    img_cv = cv2.resize(img_cv, (800,600))

    gray = cv2.cvtColor(
        img_cv,
        cv2.COLOR_BGR2GRAY
    )

    _, thresh = cv2.threshold(
        gray,
        180,
        255,
        cv2.THRESH_BINARY
    )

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

    if largest_contour is not None:

        x, y, w, h = cv2.boundingRect(
            largest_contour
        )

        center_x = x + w/2

        width = img_cv.shape[1]

        if center_x < width/3:
            location = "LEFT"

        elif center_x < 2*width/3:
            location = "CENTER"

        else:
            location = "RIGHT"

        print("LOCATION :", location)

        cv2.rectangle(
            img_cv,
            (x,y),
            (x+w,y+h),
            (0,255,0),
            3
        )

        cv2.putText(
            img_cv,
            location,
            (x,y-10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0,255,0),
            2
        )

        cv2.imshow(
            "Defect Detection",
            img_cv
        )

        cv2.waitKey(0)
        cv2.destroyAllWindows()