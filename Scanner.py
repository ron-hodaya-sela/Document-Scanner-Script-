import sys
import cv2
import matplotlib.pyplot as plt
import numpy as np



def main():
    # Check if the correct number of arguments were passed (2 arguments: path_input_img, path_output_img)
    if len(sys.argv) != 3:
        print("Usage: python Scanner.py path_input_img path_output_img ")
        sys.exit(1)

    # Assign arguments to variables
    path_input_img = sys.argv[1]
    path_output_img = sys.argv[2]

    # read the image
    image = cv2.imread(path_input_img)

    if image is None:
        print("Can't read the image")
        exit(1)

    plt.subplot(231)
    plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
    plt.title("Original")
    plt.axis('off')

    # convert the image to grayscale format
    img_gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    plt.subplot(232)
    plt.imshow(cv2.cvtColor(img_gray, cv2.COLOR_BGR2RGB))
    plt.title("Gray")
    plt.axis('off')

    # ---------------1. Binarization on the gray image -------------------

    ret, thresh = cv2.threshold(img_gray, 150, 255, cv2.THRESH_BINARY)

    plt.subplot(233)
    plt.imshow(thresh, cmap='gray')
    plt.title("Threshold")
    plt.axis('off')

    # ---------------2. Finding the bigger contour of the image -------------------

    # detect the contours on the binary image using cv2.CHAIN_APPROX_NONE
    contours, hierarchy = cv2.findContours(image=thresh, mode=cv2.RETR_TREE, method=cv2.CHAIN_APPROX_NONE)

    # take the max contour
    largest_contour = max(contours, key=cv2.contourArea)

    # draw contours on the original image
    image_copy = image.copy()
    cv2.drawContours(image=image_copy, contours=[largest_contour], contourIdx=-1, color=(255, 0, 255), thickness=30, lineType=cv2.LINE_AA)

    # see the results
    plt.subplot(234)
    plt.imshow(cv2.cvtColor(image_copy, cv2.COLOR_BGR2RGB))
    plt.title("Largest Contour")
    plt.axis('off')

    # ---------------3. Display the page by 4 points -------------------

    # Calculate the perimeter of the largest contour, and use 10% of it as the simplification factor.
    epsilon = 0.1 * cv2.arcLength(largest_contour, True)
    # Approximate the contour to a polygon with fewer vertices.
    approx = cv2.approxPolyDP(largest_contour, epsilon, True)

    # Reshape the approximated contour points into a 4x2 array (4 points with x, y coordinates)
    points = approx.reshape(4, 2)

    # Sum and diff points to identify correct order
    sum_points = points.sum(axis=1)
    diff_points = np.diff(points, axis=1)

    # Identify the four corners of the quadrilateral by comparing the sum and difference of the points' coordinates
    top_left = points[np.argmin(sum_points)]
    bottom_right = points[np.argmax(sum_points)]
    top_right = points[np.argmin(diff_points)]
    bottom_left = points[np.argmax(diff_points)]

    # Arrange the corner points in a specific order: top-left, top-right, bottom-right, bottom-left
    ordered_points = np.array([top_left, top_right, bottom_right, bottom_left], dtype="float32")

    # Calculate the distance between two opposite corners to find the width and height
    a = cv2.norm(approx[0] - approx[1], cv2.NORM_L2)  # Distance between corner 1 and corner 2 (width)
    b = cv2.norm(approx[1] - approx[2], cv2.NORM_L2)  # Distance between corner 2 and corner 3 (height)

    image_copy = image.copy()
    cv2.drawContours(image=image_copy, contours=[approx], contourIdx=-1, color=(255, 0, 255), thickness=30,
                     lineType=cv2.LINE_AA)

    print(f"approx :\n {approx}\n")
    print(f"points:\n {ordered_points}")
    # Draw each of the four points on the image
    for point in ordered_points:
        cv2.circle(image_copy, tuple(point.astype(int)), radius=40, color=(0, 255, 0),
                   thickness=-1)  # Green circles

    # Display the image with the points
    plt.subplot(235)  # Use subplot position
    plt.imshow(cv2.cvtColor(image_copy, cv2.COLOR_BGR2RGB))
    plt.title("4-points")
    plt.axis('off')

    # ---------------4. Finding width and height -------------------

    # Assign the larger value to height and the smaller one to width
    width = min(a, b)
    height = max(a, b)

    print(f'\nHeight: {height}, Width: {width},')

    # ---------------5. Transformation matrix -------------------

    # Define the destination points for the warp
    dst_points = np.float32([
        [0, 0],  # Top-left
        [width, 0],  # Top-right
        [width, height],  # Bottom-right
        [0, height]  # Bottom-left
    ])

    # Compute the perspective transformation matrix M to map the ordered points to the destination points
    M = cv2.getPerspectiveTransform(ordered_points, dst_points)

    print("\nPerspective transform matrix:")
    print(M)

    # ---------------6. Transformation on the input image -------------------

    # Apply the transformation to the image using warpPerspective
    warped_image = cv2.warpPerspective(image, M, (int(width), int(height)))

    height, width, channels = warped_image.shape
    print(f'\nHeight: {height}, Width: {width}, Channels: {channels}')

    plt.subplot(236)
    plt.imshow(cv2.cvtColor(warped_image, cv2.COLOR_BGR2RGB))
    plt.title("Straighten  Image")
    plt.axis('off')
    plt.show()

    plt.title("Result")
    plt.imshow(cv2.cvtColor(warped_image, cv2.COLOR_BGR2RGB))
    plt.axis('off')
    plt.show()

    # ---------------7. Save on disk -------------------

    # Save the final result to the specified output file
    cv2.imwrite(path_output_img + "/output.jpg", warped_image)

# Check if the script is being run directly
if __name__ == "__main__":
    main()