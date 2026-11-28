import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

departments_section = """
<!-- OUR DEPARTMENTS (SEPARATE SECTION) -->
<section class="section bg-light" style="padding-top: 20px;">
  <div class="container">
    <div class="section-title text-center">
      <h2>OUR NEW DEPARTMENTS</h2>
      <p>We have expanded our team to provide specialized care in these departments.</p>
    </div>
    <div class="services-grid">
      <div class="card service-card"><div class="service-icon"><i class="fa-solid fa-ear-listen"></i></div><h3>ENT</h3><p class="text-muted" style="font-size: 13px; margin-top: 10px;">Ear, nose, and throat specialists.</p></div>
      <div class="card service-card"><div class="service-icon"><i class="fa-solid fa-lungs"></i></div><h3>Pulmonology</h3><p class="text-muted" style="font-size: 13px; margin-top: 10px;">Respiratory and lung health care.</p></div>
      <div class="card service-card"><div class="service-icon"><i class="fa-solid fa-stomach"></i></div><h3>Gastroenterology</h3><p class="text-muted" style="font-size: 13px; margin-top: 10px;">Digestive system health.</p></div>
      <div class="card service-card"><div class="service-icon"><i class="fa-solid fa-tooth"></i></div><h3>Dental</h3><p class="text-muted" style="font-size: 13px; margin-top: 10px;">Complete dental and oral care.</p></div>
      <div class="card service-card"><div class="service-icon"><i class="fa-solid fa-eye"></i></div><h3>Ophthalmology</h3><p class="text-muted" style="font-size: 13px; margin-top: 10px;">Eye care and vision health.</p></div>
    </div>
    <div class="text-center mt-30">
      <a href="departments.html" class="btn btn-outline">View All Departments</a>
    </div>
  </div>
</section>
"""

# Replace the old banner with this actual section
banner_pattern = r'<section class="section" style="padding: 40px 0; background: var\(--primary\); color: #fff; text-align: center;">.*?</section>'
content = re.sub(banner_pattern, departments_section, content, flags=re.DOTALL)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)
