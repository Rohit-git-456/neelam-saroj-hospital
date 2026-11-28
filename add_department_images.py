import re

image_map = {
    '03': ('https://images.unsplash.com/photo-1579684385127-1ef15d508118?auto=format&fit=crop&w=600&q=80', 'Orthopaedics'),
    '04': ('https://images.unsplash.com/photo-1519494026892-80bbd2d6fd0d?auto=format&fit=crop&w=600&q=80', 'Gynaecology & Obstetrics'),
    '06': ('https://images.unsplash.com/photo-1530497610245-94d3c16cda28?auto=format&fit=crop&w=600&q=80', 'Cardiology'),
    '07': ('https://images.unsplash.com/photo-1559757175-5700dde675bc?auto=format&fit=crop&w=600&q=80', 'Neurology'),
    '08': ('https://images.unsplash.com/photo-1512678080530-7760d81faba6?auto=format&fit=crop&w=600&q=80', 'Critical Care'),
    '09': ('https://images.unsplash.com/photo-1579154204601-01588f351e67?auto=format&fit=crop&w=600&q=80', 'Diagnostics'),
    '10': ('https://images.unsplash.com/photo-1584515933487-779824d29309?auto=format&fit=crop&w=600&q=80', 'ENT'),
    '11': ('https://images.unsplash.com/photo-1583324113626-70df0f4deaab?auto=format&fit=crop&w=600&q=80', 'Pulmonology'),
    '12': ('https://images.unsplash.com/photo-1629909613654-28e377c37b09?auto=format&fit=crop&w=600&q=80', 'Gastroenterology'),
    '13': ('https://images.unsplash.com/photo-1606811841689-23dfddce3e95?auto=format&fit=crop&w=600&q=80', 'Dental'),
    '14': ('https://images.unsplash.com/photo-1516574187841-cb9cc2ca948b?auto=format&fit=crop&w=600&q=80', 'Ophthalmology')
}

def replace_icon_with_img(match):
    num = match.group(1)
    if num in image_map:
        url, alt = image_map[num]
        return f'<img src="{url}" style="width:100%; border-radius:8px; margin-bottom:15px; aspect-ratio: 16/9; object-fit: cover;" alt="{alt}">'
    return match.group(0)

with open('departments.html', 'r', encoding='utf-8') as f:
    content = f.read()

content = re.sub(r'<div class="icon">(\d{2})</div>', replace_icon_with_img, content)

with open('departments.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Images added to departments.html")
