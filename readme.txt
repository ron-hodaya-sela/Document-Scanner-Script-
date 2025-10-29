# Document Scanner Script


## Description
This script is used to process and transform an image of a document into a straightened version, removing any perspective distortion. It takes an image file as input and outputs a transformed image, where the document is aligned with the image borders.

The main steps include:
- Reading the input image.
- Converting the image to grayscale and applying binarization.
- Detecting the largest contour in the image (representing the document).
- Identifying the four corners of the document.
- Calculating the width and height of the document.
- Computing a transformation matrix to straighten the image.
- Applying the transformation to the image.
- Saving the result to disk.

Basic assumptions:
1. A page is the basic object in the image.
2. The page being photographed is a rectangular page.
3. The height of the page is greater than its width.
4. The page is brighter than the background it was photographed on.
5. The angle of rotation of the page is less than 180 degrees.
* These assumptions are fair assumptions for a camera photograph or a scanner scan.

###def main():
The main() function contains the core logic of the program, such as reading files, processing images, and displaying results. It's a good way to organize code.

###if __name__ == "__main__":
This check ensures that the code inside main() runs only when the script is executed directly, not when it's imported as a module. This is important for code reusability.
## Environment

### OS Requirements:
- This program is developed and tested on **Windows 11 home**

## Requirements
- Python 3.x (Tested with Python 3.10.7)
- OpenCV
- Matplotlib
- NumPy


## Explanation of `main()` and `if __name__ == "__main__":`


##How it Works
Input Parameters
The script expects two input parameters:
path_input_img: Path to the input image.
path_output_img: Directory path where the processed image will be saved.

Grayscale Conversion and Binarization
The image is first converted to grayscale, then binarized using a threshold to separate the content (document) from the background.

Contour Detection
The largest contour in the binary image is detected, which corresponds to the boundary of the document.

Identifying Document Corners
The script approximates the largest contour into a polygon and identifies the four corners of the document based on the contour's geometry.

Width and Height Calculation
The width and height of the document are calculated using the distances between the identified corner points.

Perspective Transformation
A transformation matrix is computed using the four corner points, and the image is transformed using this matrix to produce a straightened view of the document.

Save to Disk
The transformed image is saved to the specified output path.


##Example Usage
To run the script, use the following command:

python Scanner.py path_input_img path_output_img
Where:

path_input_img is the path to the original image (e.g., input_image.jpg).
path_output_img is the directory where the output image will be saved (e.g., output_folder).
Example:

python Scanner.py input_image.jpg output_folder
This command will process the input_image.jpg and save the straighten result in the output_folder directory as output.jpg.

##Output
The output will be the processed image with the document aligned and straightened, saved to the specified directory, the format is jpg.
