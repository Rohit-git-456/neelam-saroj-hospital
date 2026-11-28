import zipfile
import re

with zipfile.ZipFile('rishi landing page.zip', 'r') as z:
    index_content = z.read('index.html').decode('utf-8')
    style_content = z.read('css/style.css').decode('utf-8')

style_content = re.sub(
    r'\.footer-contact \{.*?color: #bcd0d2; \}', 
    '.footer-contact { display: flex; flex-wrap: wrap; justify-content: center; gap: 15px; font-size: 13px; color: #bcd0d2; }', 
    style_content, flags=re.DOTALL
)

style_content = re.sub(
    r'\.footer-bottom \{ border-top: 1px solid rgba\(255,255,255,0\.1\); padding: 15px 0; font-size: 13px; color: #bcd0d2; \}',
    '.footer-bottom { border-top: 1px solid rgba(255,255,255,0.1); padding: 15px 15px 30px; font-size: 12px; color: #bcd0d2; }',
    style_content
)

old_mobile_bar = r'\.mobile-bar \{ position: fixed; bottom: 0; left: 0; right: 0; background: #fff; border-top: 1px solid var\(--border\); display: grid; grid-template-columns: repeat\(3, 1fr\); z-index: 1100; box-shadow: 0 -4px 10px rgba\(0,0,0,0\.05\); \}'
new_mobile_bar = '.mobile-bar { position: fixed; bottom: 20px; left: 15px; right: 15px; background: rgba(255, 255, 255, 0.95); backdrop-filter: blur(15px); -webkit-backdrop-filter: blur(15px); border: 1px solid rgba(255, 255, 255, 0.6); display: flex; justify-content: space-around; padding: 12px; border-radius: 30px; z-index: 1100; box-shadow: 0 10px 25px rgba(0,0,0,0.1); }'
style_content = re.sub(old_mobile_bar, new_mobile_bar, style_content)

style_content = re.sub(
    r'\.mobile-bar a \{ padding: 12px 5px; text-align: center; font-size: 13px; font-weight: 600; color: var\(--text\); border-right: 1px solid var\(--border\); display: flex; flex-direction: column; align-items: center; gap: 4px; \}',
    '.mobile-bar a { flex: 1; text-align: center; display: flex; flex-direction: column; align-items: center; gap: 4px; font-size: 11px; font-weight: 700; color: var(--muted); text-transform: uppercase; transition: all 0.3s; }',
    style_content
)
style_content = re.sub(
    r'\.mobile-bar a i \{ font-size: 20px; color: var\(--primary\); \}',
    '.mobile-bar a i { font-size: 20px; margin-bottom: 2px; }',
    style_content
)
style_content = re.sub(
    r'\.mobile-bar a:last-child \{ border-right: none; \}',
    '.mobile-bar a:hover { color: var(--primary); transform: translateY(-2px); }',
    style_content
)

with open('css/style.css', 'w', encoding='utf-8') as f:
    f.write(style_content)

index_content = index_content.replace(
    '<meta name="viewport" content="width=device-width, initial-scale=1.0">',
    '<meta name="google-site-verification" content="8TKHp1JjsLUc6Dy1_XNn-i1N0tjQQmt-Tqq0nM4gfTw" />\n<meta name="viewport" content="width=device-width, initial-scale=1.0">'
)
index_content = re.sub(r'<a href="https://wa\.me/[^"]+"><i class="fa-brands fa-whatsapp"></i> WhatsApp</a>', '', index_content)
index_content = index_content.replace('> Appt</a>', '> Appointment</a>')
index_content = re.sub(
    r'(<button class="menu-btn"[^>]*>).*?(</button>)', 
    r'\1<i class="fa-solid fa-bars"></i>\2', 
    index_content
)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(index_content)

print("Restored original UI and re-applied essential fixes.")
