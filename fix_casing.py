import re
import os

markdown_file = '3. Internet & Componets.md'

if not os.path.exists(markdown_file):
    print("File not found")
    exit()

with open(markdown_file, 'r', encoding='utf-8') as f:
    content = f.read()

# Get all files in images directory with correct casing
images_dir = 'images'
actual_images = {}
for f in os.listdir(images_dir):
    actual_images[f.lower()] = f

def replace_img_src(match):
    full_match = match.group(0)
    src_path = match.group(1)
    
    # Extract filename
    filename = src_path.split('/')[-1]
    
    # Check if filename exists (case insensitive)
    if filename.lower() in actual_images:
        correct_filename = actual_images[filename.lower()]
        
        # Replace only the filename part in the src
        if filename != correct_filename:
            print(f"Fixing casing: {filename} -> {correct_filename}")
            return full_match.replace(filename, correct_filename)
            
    return full_match

# Find img tags and fix src
content = re.sub(r'<img[^>]+src="([^"]+)"', replace_img_src, content)

with open(markdown_file, 'w', encoding='utf-8') as f:
    f.write(content)

print('Done fixing image cases.')
