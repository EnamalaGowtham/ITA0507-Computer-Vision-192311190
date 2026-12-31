
import cv2
import matplotlib.pyplot as plt

# Define histogram analysis function
def analyze_histogram(image_path):

    # Read the input image
    img = cv2.imread(image_path)

    # Check image
    if img is None:
        print("Image not found")
        return

    # Define colour channels
    colors = ('b', 'g', 'r')
    names = ('Blue', 'Green', 'Red')

    # Create histogram graph
    plt.figure(figsize=(10, 5))

    # Calculate histogram for each channel
    for i, color in enumerate(colors):

        hist = cv2.calcHist(
            [img], [i], None, [256], [0, 256]
        )

        # Plot histogram
        plt.plot(hist, color=color, label=names[i])

    # Add graph details
    plt.title("RGB Colour Histogram")
    plt.xlabel("Pixel Intensity")
    plt.ylabel("Number of Pixels")
    plt.legend()
    plt.grid()

    # Display histogram
    plt.show()


# Call the function
analyze_histogram(
    "C:/Users/gouth/Desktop/Lab Manual/sample.jpg"
)
