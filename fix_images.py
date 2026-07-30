import re

file_path = 'module_1_computer_fundamentals.md'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Pattern to find '### Original Picture\n![alt](path)\n' and remove it, while capturing alt and path.
# But wait, we need to associate it with the preceding '## Number. Topic'
# Since the structure is consistent, we can just find the Original Picture block, 
# extract the path, and then find the preceding '## ' heading.

# A better way is to split by '## ', process each section, and then join back.
sections = content.split('## ')
new_sections = [sections[0]]

for sec in sections[1:]:
    # find image
    img_match = re.search(r'### Original Picture\s*\n!\[(.*?)\]\((.*?)\)\s*\n', sec)
    if img_match:
        alt_text = img_match.group(1)
        img_path = img_match.group(2)
        # remove the original picture section
        sec = sec[:img_match.start()] + sec[img_match.end():]
        
        # split the section into the first line (heading) and the rest
        lines = sec.split('\n', 1)
        heading = lines[0]
        rest = lines[1] if len(lines) > 1 else ''
        
        # reconstruct the section
        img_tag = f'<img src="{img_path}" alt="{alt_text}" width="200" align="right" style="margin: 10px;">'
        sec = f'{heading}\n{img_tag}\n{rest}'
    
    new_sections.append(sec)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write('## '.join(new_sections))

print("Modified successfully")
