import re
import os

files = ['module_3_internet_and_components.md', 'module_4_computer_communications.md']
for file in files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Find terms defined in "Precise Topic Nomenclature"
    # Format is usually **Term**: Definition.
    terms = re.findall(r'\*\*(.*?)\*\*:', content)
    
    # Also find headings
    headings = re.findall(r'## \d+\. (.*?)\n', content)
    for h in headings:
        terms.append(h.split(' (')[0].strip())
        if '(' in h:
            terms.append(h.split('(')[1].split(')')[0].strip())

    terms = list(set(terms))
    # Filter out empty or very short terms
    terms = [t for t in terms if len(t) > 3]

    # Sort by length descending to replace longer terms first
    terms.sort(key=len, reverse=True)

    for term in terms:
        # Replace only if it is not already bolded or in a heading or image tag
        # Use a negative lookbehind and lookahead to avoid double bolding
        # Also avoid replacing inside URLs or image tags
        pattern = re.compile(r'(?<!\*\*)(?<!\[)(?<!\w)(' + re.escape(term) + r')(?!\w)(?!\*\*)(?!\])', re.IGNORECASE)
        content = pattern.sub(r'**\1**', content)

    # Convert <b> tags to ** (if any)
    content = re.sub(r'<b>(.*?)</b>', r'**\1**', content)

    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print('Done applying bolding to new modules.')
