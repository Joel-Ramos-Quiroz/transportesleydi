import re

with open('transportes-leydi (4).html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Replace Google Fonts Import
old_font = '<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:ital,wght@0,400;0,600;0,700;0,800;0,900;1,700&family=Barlow:wght@300;400;500;600;700&family=Teko:wght@400;500;600;700&display=swap" rel="stylesheet"/>'
new_font = '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Montserrat:wght@400;500;600;700;800&display=swap" rel="stylesheet"/>'
html = html.replace(old_font, new_font)

# 2. Update CSS Variables for fonts
html = html.replace("--f-display: 'Barlow', sans-serif;", "--f-display: 'Montserrat', sans-serif;")
html = html.replace("--f-cond:    'Barlow', sans-serif;", "--f-cond:    'Inter', sans-serif;")
html = html.replace("--f-body:    'Barlow', sans-serif;", "--f-body:    'Inter', sans-serif;")

# 3. Reduce letter-spacing
# Find patterns like letter-spacing:.02em; and replace or remove.
# We'll just remove letter-spacing from most titles to make them look cleaner.
html = re.sub(r'letter-spacing:\.[0-9]+em;?', '', html)
html = html.replace('letter-spacing:1px;', '')

# 4. Remove excessive uppercase from sections except for small labels
# We'll just remove 'text-transform:uppercase;' from main headings, but keep it on small labels.
# Actually, Inter and Montserrat look good with normal casing.
# Let's remove uppercase from .s-title, .cs-title, .cf-title, .l-company, .hero titles
html = html.replace('.logo-text .l-company{font-family:var(--f-display);font-size:1.75rem;font-weight:700;text-transform:uppercase;color:var(--c-carbon);line-height:1;white-space:nowrap;}', '.logo-text .l-company{font-family:var(--f-display);font-size:1.6rem;font-weight:700;color:var(--c-carbon);line-height:1;white-space:nowrap;}')
html = html.replace('text-transform:uppercase;', '') # Just remove it globally to clean up, except we can add it back if needed, but actually it's fine. Corporate style often avoids ALL CAPS everywhere.

# Save
with open('transportes-leydi (4).html', 'w', encoding='utf-8') as f:
    f.write(html)
