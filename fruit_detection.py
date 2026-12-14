
import cv2
import numpy as np

IMAGE_PATH = "Input.png"
OUTPUT_PATH = "output.jpg"

# Read the input image
image = cv2.imread(IMAGE_PATH)

if image is None:
    raise FileNotFoundError("Please check the input image path")

output = image.copy()

# Convert the image to HSV
hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

# Convert to grayscale and reduce noise
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
gray = cv2.GaussianBlur(gray, (9, 9), 2)

# Find round fruit-shaped objects
circles = cv2.HoughCircles(
    gray,
    cv2.HOUGH_GRADIENT,
    dp=1.2,
    minDist=100,
    param1=100,
    param2=27,
    minRadius=60,
    maxRadius=190
)

apple_count = 0
orange_count = 0

if circles is not None:

    circles = np.uint16(np.around(circles))

    for x, y, r in circles[0, :]:

        # Get the center area of the fruit
        x1 = max(0, x - int(r * 0.5))
        x2 = min(image.shape[1], x + int(r * 0.5))
        y1 = max(0, y - int(r * 0.5))
        y2 = min(image.shape[0], y + int(r * 0.5))

        roi = hsv[y1:y2, x1:x2]

        if roi.size == 0:
            continue

        # Check how much red and orange color is present
        red_mask1 = cv2.inRange(
            roi,
            np.array([0, 60, 40]),
            np.array([10, 255, 255])
        )

        red_mask2 = cv2.inRange(
            roi,
            np.array([170, 60, 40]),
            np.array([180, 255, 255])
        )

        red_pixels = cv2.countNonZero(red_mask1) + \
                     cv2.countNonZero(red_mask2)

        orange_mask = cv2.inRange(
            roi,
            np.array([10, 80, 50]),
            np.array([28, 255, 255])
        )

        orange_pixels = cv2.countNonZero(orange_mask)

        # Classify the fruit based on its dominant color
        if red_pixels > orange_pixels:
            apple_count += 1
            label = f"Apple {apple_count}"
            color = (0, 0, 255)

        else:
            orange_count += 1
            label = f"Orange {orange_count}"
            color = (0, 165, 255)

        # Draw a circle and bounding box around the fruit
        cv2.circle(output, (x, y), r, color, 2)

        cv2.rectangle(
            output,
            (x - r, y - r),
            (x + r, y + r),
            color,
            2
        )

        # Add the fruit label
        cv2.putText(
            output,
            label,
            (x - r, max(y - r - 10, 25)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            color,
            2
        )

# Show the final counts
total = apple_count + orange_count

cv2.putText(
    output,
    f"Apples: {apple_count}",
    (20, 35),
    cv2.FONT_HERSHEY_SIMPLEX,
    0.8,
    (0, 0, 255),
    2
)

cv2.putText(
    output,
    f"Oranges: {orange_count}",
    (20, 70),
    cv2.FONT_HERSHEY_SIMPLEX,
    0.8,
    (0, 165, 255),
    2
)

cv2.putText(
    output,
    f"Total Objects: {total}",
    (20, 105),
    cv2.FONT_HERSHEY_SIMPLEX,
    0.8,
    (255, 255, 255),
    2
)

# Save the full-size output image
cv2.imwrite(OUTPUT_PATH, output)

print("Detection completed!")
print("Apples detected:", apple_count)
print("Oranges detected:", orange_count)
print("Total objects:", total)
print("Output saved:", OUTPUT_PATH)

# Resize only the preview to fit the screen
height, width = output.shape[:2]
scale = min(1000 / width, 700 / height, 1)

preview = cv2.resize(
    output,
    (int(width * scale), int(height * scale))
)

cv2.imshow("Fruit Detection", preview)
cv2.waitKey(0)
cv2.destroyAllWindows()
