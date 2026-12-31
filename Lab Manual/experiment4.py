
import cv2
import matplotlib.pyplot as plt

# Read the input image
img = cv2.imread("C:/Users/gouth/Desktop/Lab Manual/sample.jpg")

# Check image
if img is None:
    print("Image not found")
else:

    # Convert colour image into grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Apply histogram equalization
    equalized = cv2.equalizeHist(gray)

    # Display original image
    cv2.imshow("Original Grayscale Image", gray)

    # Display equalized image
    cv2.imshow("Equalized Image", equalized)

    # Plot original histogram
    plt.figure(figsize=(10, 5))

    plt.subplot(1, 2, 1)
    plt.hist(gray.ravel(), 256, [0, 256])
    plt.title("Original Histogram")
    plt.xlabel("Pixel Intensity")
    plt.ylabel("Frequency")

    # Plot equalized histogram
    plt.subplot(1, 2, 2)
    plt.hist(equalized.ravel(), 256, [0, 256])
    plt.title("Equalized Histogram")
    plt.xlabel("Pixel Intensity")
    plt.ylabel("Frequency")

    plt.tight_layout()
    plt.show()

    # Wait for key press
    cv2.waitKey(0)

    # Close all windows
    cv2.destroyAllWindows()
