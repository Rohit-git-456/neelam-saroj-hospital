import glob

for f in glob.glob('*.html'):
    try:
        with open(f, 'r', encoding='utf-8', errors='ignore') as file:
            content = file.read()
        new_content = content.replace('> Appt</a>', '> Appointment</a>')
        if new_content != content:
            with open(f, 'w', encoding='utf-8') as file:
                file.write(new_content)
            print(f"Updated {f}")
    except Exception as e:
        print(f"Error on {f}: {e}")
