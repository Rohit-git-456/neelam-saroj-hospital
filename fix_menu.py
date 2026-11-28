import glob
import re

for f in glob.glob('*.html'):
    try:
        with open(f, 'r', encoding='utf-8', errors='ignore') as file:
            content = file.read()
            
        # Replace the contents of the menu-btn with fontawesome icon
        new_content = re.sub(
            r'(<button class="menu-btn"[^>]*>).*?(</button>)', 
            r'\1<i class="fa-solid fa-bars"></i>\2', 
            content
        )
        
        if new_content != content:
            with open(f, 'w', encoding='utf-8') as file:
                file.write(new_content)
            print(f"Fixed menu icon in {f}")
    except Exception as e:
        print(f"Error on {f}: {e}")
