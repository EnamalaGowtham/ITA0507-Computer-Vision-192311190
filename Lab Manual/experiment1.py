
import cv2

# Step 1: Read the original image
img = cv2.imread("C:/Users/gouth/Desktop/Lab Manual/sample.jpg")

# Step 2: Check whether image is loaded
if img is None:
    print("Image not found. Check the image path.")
else:

    # Step 3: Convert image into grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Step 4: Display original image
    cv2.imshow("Original Image", img)

    # Step 5: Display grayscale image
    cv2.imshow("Grayscale Image", gray)

    # Step 6: Wait for key press
    cv2.waitKey(0)

    # Step 7: Close all windows
    cv2.destroyAllWindows()
