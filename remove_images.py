import re

# We will recreate departments.html from services.html, but strip ALL images and use icons.
with open('services.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Make it departments.html
content = content.replace('<title>Our Medical Services', '<title>Our Departments')
content = content.replace('Home / Services', 'Home / Departments')
content = content.replace('<div class="eyebrow">Medical services</div><h1>Our Medical Services</h1>', '<div class="eyebrow">Hospital Departments</div><h1>Our Departments</h1>')
content = content.replace('Explore the key specialties and healthcare services', 'Explore the specialized medical departments')
content = content.replace('<a href="services.html">Services</a>', '<a href="services.html">Services</a><a href="departments.html" class="active">Departments</a>')

# Remove images and add icons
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

with open('departments.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Images removed and replaced with uniform icons in departments.html.")
