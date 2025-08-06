from utils.vision import capture_image, read_text_from_image

filename = capture_image()
text = read_text_from_image(filename)
print("Extracted Text:", text)
