from PIL import Image
import os

# Path to the logo
logo_path = r"c:\Users\Sahana P\OneDrive\Attachments\Desktop\Documents\WEB\images\LOGO.jpeg"
output_path = r"c:\Users\Sahana P\OneDrive\Attachments\Desktop\Documents\WEB\images\LOGO.png"

# Open the image
img = Image.open(logo_path)

# Convert to RGBA if not already
if img.mode != 'RGBA':
    img = img.convert('RGBA')

# Get image data
data = img.getdata()
new_data = []

# Threshold for black (adjust if needed)
threshold = 30

# Make black pixels transparent
for item in data:
    # Check if pixel is black (R, G, B all below threshold)
    if item[0] < threshold and item[1] < threshold and item[2] < threshold:
        new_data.append((255, 255, 255, 0))  # Transparent
    else:
        new_data.append(item)

img.putdata(new_data)

# Save as PNG to preserve transparency
img.save(output_path)
print(f"Success! Image saved to: {output_path}")
print("The black background has been removed and replaced with transparency.")
