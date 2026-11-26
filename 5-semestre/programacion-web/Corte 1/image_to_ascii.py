
import sys
from PIL import Image

# ASCII characters used to build the output text
ASCII_CHARS = ["@", "#", "S", "%", "?", "*", "+", ";", ":", ",", "."]

def resize_image(image, new_width=100):
    """Resizes an image while maintaining aspect ratio."""
    width, height = image.size
    ratio = height / width
    new_height = int(new_width * ratio)
    resized_image = image.resize((new_width, new_height))
    return resized_image

def grayify(image):
    """Converts an image to grayscale."""
    return image.convert("L")

def pixels_to_ascii(image):
    """Converts grayscale pixels to ASCII characters."""
    pixels = image.getdata()
    characters = "".join([ASCII_CHARS[pixel * (len(ASCII_CHARS) -1) // 255] for pixel in pixels])
    return characters

def image_to_ascii(image_path, new_width=100):
    """Main function to convert an image to ASCII art."""
    try:
        image = Image.open(image_path)
    except Exception as e:
        print(f"Unable to open image file {image_path}.")
        print(e)
        return

    # convert image to ascii
    new_image_data = pixels_to_ascii(grayify(resize_image(image)))

    # format
    pixel_count = len(new_image_data)
    ascii_image = " ".join([new_image_data[i:(i+new_width)] for i in range(0, pixel_count, new_width)])

    # print result
    print(ascii_image)

import tkinter as tk
from tkinter import filedialog

def main():
    """Main function to run the image to ASCII converter with a file dialog."""
    # Set up the tkinter root window
    root = tk.Tk()
    root.withdraw()  # Hide the main window

    # Open a file dialog to select an image
    image_path = filedialog.askopenfilename(
        title="Select an image file",
        filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp *.gif"), ("All files", "*.*")]
    )

    if not image_path:
        print("No image selected. Exiting.")
        return

    image_to_ascii(image_path)


if __name__ == '__main__':
    main()
