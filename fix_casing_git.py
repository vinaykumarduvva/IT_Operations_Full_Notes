import re
import os
import subprocess

markdown_file = '3. Internet & Componets.md'

with open(markdown_file, 'r', encoding='utf-8') as f:
    content = f.read()

# Get git tracked files to get EXACT correct casing for GitHub
git_files = subprocess.check_output(['git', 'ls-files', 'images']).decode('utf-8').splitlines()

actual_images = {}
for f in git_files:
    filename = f.split('/')[-1]
    actual_images[filename.lower()] = filename

def replace_img_src(match):
    full_match = match.group(0)
    src_path = match.group(1)
    
    filename = src_path.split('/')[-1]
    
    if filename.lower() in actual_images:
        correct_filename = actual_images[filename.lower()]
        
        if filename != correct_filename:
            print(f"Fixing casing: {filename} -> {correct_filename}")
            return full_match.replace(filename, correct_filename)
            
    return full_match

content = re.sub(r'<img[^>]+src="([^"]+)"', replace_img_src, content)

with open(markdown_file, 'w', encoding='utf-8') as f:
    f.write(content)

print('Done fixing image cases using git ls-files.')
