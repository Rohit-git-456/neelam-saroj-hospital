import re

with open('services.html', 'r', encoding='utf-8') as f:
    content = f.read()

# General Medicine -> 01
content = re.sub(
    r'<img src="images/general_medicine\.png"[^>]*>',
    '<div class="icon">01</div>',
    content
)

# General Surgery -> 02
content = re.sub(
    r'<img src="images/general_surgery\.png"[^>]*>',
    '<div class="icon">02</div>',
    content
)

# Paediatrics -> 05
content = re.sub(
    r'<img src="images/paediatrics\.png"[^>]*>',
    '<div class="icon">05</div>',
    content
)

with open('services.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Images removed and replaced with uniform icons in services.html.")
