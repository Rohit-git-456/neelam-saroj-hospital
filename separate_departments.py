import re

# 1. Create departments.html from services.html
with open('services.html', 'r', encoding='utf-8') as f:
    services_content = f.read()

departments_content = services_content.replace('<title>Our Medical Services', '<title>Our Departments')
departments_content = departments_content.replace('Home / Services', 'Home / Departments')
departments_content = departments_content.replace('<div class="eyebrow">Medical services</div><h1>Our Medical Services</h1>', '<div class="eyebrow">Hospital Departments</div><h1>Our Departments</h1>')
departments_content = departments_content.replace('Explore the key specialties and healthcare services', 'Explore the specialized medical departments')

# Update active link in navbar (optional, but good practice)
departments_content = departments_content.replace('<a href="services.html">Services</a>', '<a href="services.html">Services</a><a href="departments.html" class="active">Departments</a>')

with open('departments.html', 'w', encoding='utf-8') as f:
    f.write(departments_content)

# 2. Update index.html
with open('index.html', 'r', encoding='utf-8') as f:
    index_content = f.read()

# Add to navbar
index_content = index_content.replace('<a href="services.html">Services</a>', '<a href="services.html">Services</a><a href="departments.html">Departments</a>')

# Remove the 5 recently added departments from index.html to separate them
to_remove = """<div class="card service-card"><div class="service-icon"><i class="fa-solid fa-ear-listen"></i></div><h3>ENT</h3><p class="text-muted" style="font-size: 13px; margin-top: 10px;">Ear, nose, and throat specialists.</p></div>
<div class="card service-card"><div class="service-icon"><i class="fa-solid fa-lungs"></i></div><h3>Pulmonology</h3><p class="text-muted" style="font-size: 13px; margin-top: 10px;">Respiratory and lung health care.</p></div>
<div class="card service-card"><div class="service-icon"><i class="fa-solid fa-stomach"></i></div><h3>Gastro</h3><p class="text-muted" style="font-size: 13px; margin-top: 10px;">Digestive system health.</p></div>
<div class="card service-card"><div class="service-icon"><i class="fa-solid fa-tooth"></i></div><h3>Dental</h3><p class="text-muted" style="font-size: 13px; margin-top: 10px;">Complete dental and oral care.</p></div>
<div class="card service-card"><div class="service-icon"><i class="fa-solid fa-eye"></i></div><h3>Ophthalmology</h3><p class="text-muted" style="font-size: 13px; margin-top: 10px;">Eye care and vision health.</p></div>
"""
index_content = index_content.replace(to_remove, '')

# Add a dedicated Departments banner button below the services section
departments_banner = """
<section class="section" style="padding: 40px 0; background: var(--primary); color: #fff; text-align: center;">
  <div class="container">
    <h2 style="color: #fff; margin-bottom: 10px;">Looking for a specific department?</h2>
    <p style="margin-bottom: 20px; font-size: 16px;">We have expanded our team to include ENT, Pulmonology, Gastroenterology, Dental, and Ophthalmology.</p>
    <a href="departments.html" class="btn btn-outline" style="border-color: #fff; color: #fff;">View All Departments</a>
  </div>
</section>
"""
index_content = index_content.replace('</section>\n\n<!-- OUR DOCTORS -->', '</section>\n' + departments_banner + '\n<!-- OUR DOCTORS -->')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(index_content)

print("Created departments.html and updated index.html")
