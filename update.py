import re

with open('transportes-leydi (4).html', 'r', encoding='utf-8') as f:
    html = f.read()

# Replace palette
new_root = '''
:root{
  --c-black:   #011e30;
  --c-carbon:  #012e4a;
  --c-steel:   #014973;
  --c-iron:    #014973; 
  --c-slate:   #046BD2; 
  --c-orange:  #D4A017; 
  --c-orange2: #b58813;
  --c-orange3: #f2ba24;
  --c-amber:   #E8700A;
  --c-white:   #FFFFFF;
  --c-ice:     #F9FAFB;
  --c-fog:     #F3F4F6;
  --c-mist:    #E5E7EB;
  --c-silver:  #9CA3AF;
  --c-smoke:   #4B5563;
  --c-text:    #1F2937;
  --c-cream:   #FFFFFF;
  --c-gold:    #D4A017;

  --f-display: 'Barlow', sans-serif;
  --f-cond:    'Barlow', sans-serif;
  --f-body:    'Barlow', sans-serif;

  --r:   4px;
  --r2:  8px;
  --t:   .25s cubic-bezier(.4,0,.2,1);
  --sh:  0 10px 40px rgba(1,73,115,0.08);
  --sh2: 0 4px 14px rgba(1,73,115,0.06);
}'''
html = re.sub(r':root\s*\{[^}]+\}', new_root, html, 1)

# Modify Typography: remove italic, make uppercase normal, weight 800 to 700
html = html.replace('font-style:italic;', '')
html = html.replace('font-style:italic', '')
html = html.replace('font-weight:900', 'font-weight:700')
html = html.replace('font-weight:800', 'font-weight:700')

# Remove clip-paths from buttons and add border radius
html = re.sub(r'clip-path:polygon\([^)]+\);?', 'border-radius:6px;', html)

# Fix background colors in topbar
html = html.replace('background:#060C05;', 'background:#011e30;')
html = html.replace('background:#050A04;', 'background:#011e30;')

# Fix hero
html = html.replace('background:linear-gradient(110deg,rgba(8,12,18,.93) 0%,rgba(17,24,39,.80) 45%,rgba(28,38,54,.55) 75%,rgba(249,115,22,.12) 100%)', 'background:linear-gradient(110deg,rgba(1,29,48,.90) 0%,rgba(1,73,115,.75) 45%,rgba(4,107,210,.5) 100%)')
html = html.replace('background:rgba(10,15,8,.78);', 'background:rgba(255,255,255,.95); border:1px solid #E5E7EB;')
html = html.replace('background:rgba(10,15,8,.92);', 'background:rgba(255,255,255,.98); border-top:2px solid var(--c-slate); box-shadow:0 -4px 20px rgba(0,0,0,0.05);')

# Fix panels and text colors in hero
html = html.replace('color:var(--c-white);line-height:.95;margin-bottom:4px', 'color:var(--c-carbon);line-height:.95;margin-bottom:4px')
html = re.sub(r'\.hero-panel\{[^\}]+\}', '.hero-panel{background:#fff;border-radius:12px;box-shadow:var(--sh);padding:32px;animation:hup .6s .45s ease both}', html)
html = html.replace('.hkpi{background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.05)', '.hkpi{background:var(--c-ice);border:1px solid var(--c-fog);border-radius:6px')
html = html.replace('.hkpi-num{font-family:var(--f-display);font-size:2.8rem;font-weight:700;letter-spacing:.02em;color:var(--c-white)', '.hkpi-num{font-family:var(--f-display);font-size:2.8rem;font-weight:700;letter-spacing:.02em;color:var(--c-slate)')
html = html.replace('.hkpi-lbl{font-family:var(--f-cond);font-size:.95rem;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:rgba(255,255,255,.35)', '.hkpi-lbl{font-family:var(--f-cond);font-size:.95rem;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:var(--c-smoke)')
html = html.replace('.hc-row{display:flex;align-items:center;gap:10px;font-family:var(--f-cond);font-size:1.1rem;font-weight:600;color:rgba(255,255,255,.72)', '.hc-row{display:flex;align-items:center;gap:10px;font-family:var(--f-cond);font-size:1.1rem;font-weight:600;color:var(--c-carbon)')

# Fix stats bar
html = html.replace('.hs-num{font-family:var(--f-display);font-size:2.4rem;font-weight:700;color:var(--c-white)', '.hs-num{font-family:var(--f-display);font-size:2.4rem;font-weight:700;color:var(--c-slate)')
html = html.replace('.hs-label{font-family:var(--f-cond);font-size:.95rem;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:rgba(255,255,255,.32)', '.hs-label{font-family:var(--f-cond);font-size:.95rem;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:var(--c-smoke)')
html = html.replace('.hs-item{padding:18px 0;text-align:center;border-right:1px solid rgba(255,255,255,.05)', '.hs-item{padding:18px 0;text-align:center;border-right:1px solid var(--c-fog)')

# Fix Logo SVG colors
html = html.replace("""<rect width="96" height="96" rx="24" fill="#1A2614"/>""", """<rect width="96" height="96" rx="24" fill="#014973"/>""")
html = html.replace("""<rect x="15" y="26" width="38" height="26" rx="2" fill="#2D4220"/>""", """<rect x="15" y="26" width="38" height="26" rx="2" fill="#046BD2"/>""")
html = html.replace("""<rect x="52" y="20" width="28" height="32" rx="3" fill="#E8700A"/>""", """<rect x="52" y="20" width="28" height="32" rx="3" fill="#D4A017"/>""")
html = html.replace("""fill="#E8700A" font-weight="600" letter-spacing="4">LEYDI""", """fill="#D4A017" font-weight="600" letter-spacing="4">LEYDI""")

# Save
with open('transportes-leydi (4).html', 'w', encoding='utf-8') as f:
    f.write(html)
