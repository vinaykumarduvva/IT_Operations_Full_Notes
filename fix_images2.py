import re

file_path = 'module_1_computer_fundamentals.md'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace block
# Pattern: 
# ### Original Picture
# ![alt](path)
# We want to remove this, and put <img src="path" alt="alt" width="200" align="right" style="margin: 10px;">
# right after the ## topic heading.

# Actually, the easiest way is to just replace the image markdown with the HTML tag in place, 
# and it will still render fine (though maybe not exactly at the top of the section, but inline where it was).
# Let's try to just replace it inline first. The user asked "beside the topic as a small reference image."
# So putting it beside the text is what lign="right" does. 

content = re.sub(
    r'### Original Picture\s*!\[([^\]]+)\]\(([^)]+)\)',
    r'<img src="\2" alt="\1" width="200" align="right" style="margin: 10px; margin-top: -40px;">',
    content
)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Replaced inline")
