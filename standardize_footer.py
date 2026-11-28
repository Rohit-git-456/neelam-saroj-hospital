import glob
import re

# 1. Read the correct footer and mobile-bar from index.html
try:
    with open('index.html', 'r', encoding='utf-8') as f:
        index_content = f.read()
        
    # Extract footer
    footer_match = re.search(r'(<footer class="main-footer">.*?</footer>)', index_content, re.DOTALL)
    correct_footer = footer_match.group(1) if footer_match else None
    
    # Extract mobile bar
    mobile_bar_match = re.search(r'(<div class="mobile-bar">.*?</div>)', index_content, re.DOTALL)
    correct_mobile_bar = mobile_bar_match.group(1) if mobile_bar_match else None
    
    if not correct_footer or not correct_mobile_bar:
        print("Could not find footer or mobile bar in index.html")
        exit(1)
        
    print("Successfully extracted correct footer and mobile bar from index.html")
    
except Exception as e:
    print(f"Error reading index.html: {e}")
    exit(1)

# 2. Apply to all other HTML files
for file in glob.glob('*.html'):
    if file == 'index.html' or file == 'old-home-page.html':
        continue
        
    try:
        with open(file, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
            
        modified = False
        
        # Replace footer
        new_content = re.sub(r'<footer class="main-footer">.*?</footer>', correct_footer, content, flags=re.DOTALL)
        if new_content != content:
            content = new_content
            modified = True
            
        # Replace mobile-bar (it might have different contents, so we match the div)
        new_content = re.sub(r'<div class="mobile-bar">.*?</div>', correct_mobile_bar, content, flags=re.DOTALL)
        if new_content != content:
            content = new_content
            modified = True
            
        # Some pages might not have a mobile-bar at all, if they don't, we can add it before the whatsapp float
        if '<div class="mobile-bar">' not in content:
            # Insert before <!-- WhatsApp Floating Button --> or <script
            content = re.sub(r'(<!-- WhatsApp Floating Button -->|<script src="js/script.js"></script>)', 
                             correct_mobile_bar + r'\n\n\1', content)
            modified = True
            
        if modified:
            with open(file, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"Standardized {file}")
            
    except Exception as e:
        print(f"Error processing {file}: {e}")
