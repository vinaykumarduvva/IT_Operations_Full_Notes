import re
import os

files = [
    'module_1_computer_fundamentals.md',
    'module_2_operating_systems.md',
    'module_3_internet_and_components.md',
    'module_4_computer_communications.md'
]

for file in files:
    if not os.path.exists(file):
        continue
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Function to remove ** from the matched alt string
    def remove_bold(match):
        return match.group(0).replace('**', '')

    # Replace ** inside alt="..."
    content = re.sub(r'alt="[^"]*"', remove_bold, content)

    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print('Done fixing alt tags.')
