import re

# Update index.html
with open('index.html', 'r', encoding='utf-8') as f:
    index_content = f.read()

new_index_services = """<div class="card service-card"><div class="service-icon"><i class="fa-solid fa-ear-listen"></i></div><h3>ENT</h3><p class="text-muted" style="font-size: 13px; margin-top: 10px;">Ear, nose, and throat specialists.</p></div>
<div class="card service-card"><div class="service-icon"><i class="fa-solid fa-lungs"></i></div><h3>Pulmonology</h3><p class="text-muted" style="font-size: 13px; margin-top: 10px;">Respiratory and lung health care.</p></div>
<div class="card service-card"><div class="service-icon"><i class="fa-solid fa-stomach"></i></div><h3>Gastro</h3><p class="text-muted" style="font-size: 13px; margin-top: 10px;">Digestive system health.</p></div>
<div class="card service-card"><div class="service-icon"><i class="fa-solid fa-tooth"></i></div><h3>Dental</h3><p class="text-muted" style="font-size: 13px; margin-top: 10px;">Complete dental and oral care.</p></div>
<div class="card service-card"><div class="service-icon"><i class="fa-solid fa-eye"></i></div><h3>Ophthalmology</h3><p class="text-muted" style="font-size: 13px; margin-top: 10px;">Eye care and vision health.</p></div>
"""

# Insert before "Other Specialties"
index_content = index_content.replace(
    '<div class="card service-card"><div class="service-icon"><i class="fa-solid fa-ellipsis"></i></div><h3>Other Specialties</h3>',
    new_index_services + '<div class="card service-card"><div class="service-icon"><i class="fa-solid fa-ellipsis"></i></div><h3>Other Specialties</h3>'
)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(index_content)


# Update services.html
with open('services.html', 'r', encoding='utf-8') as f:
    services_content = f.read()

new_services = """<div class="card"><div class="icon">10</div><h3>ENT</h3><p>Specialized treatment for Ear, Nose, and Throat disorders.</p></div>
<div class="card"><div class="icon">11</div><h3>Pulmonology</h3><p>Expert care for respiratory and lung health conditions.</p></div>
<div class="card"><div class="icon">12</div><h3>Gastro</h3><p>Consultation and treatment for digestive system issues.</p></div>
<div class="card"><div class="icon">13</div><h3>Dental</h3><p>Complete dental checkups, surgeries, and oral care.</p></div>
<div class="card"><div class="icon">14</div><h3>Ophthalmology</h3><p>Comprehensive eye care and vision health services.</p></div>
"""

# Insert before </div></div><div class="notice">
services_content = services_content.replace(
    '</div><div class="notice">',
    new_services + '</div><div class="notice">'
)

with open('services.html', 'w', encoding='utf-8') as f:
    f.write(services_content)

print("Added new departments successfully.")
