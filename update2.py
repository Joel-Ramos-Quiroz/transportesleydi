import re

with open('transportes-leydi (4).html', 'r', encoding='utf-8') as f:
    html = f.read()

# Fix Servicios cards
html = html.replace('.card-serv{background:var(--c-carbon);border:1px solid rgba(255,255,255,.04);', '.card-serv{background:var(--c-white);border:1px solid var(--c-mist);box-shadow:var(--sh2);')
html = html.replace('.card-serv:hover{border-color:var(--c-orange);background:var(--c-steel);', '.card-serv:hover{border-color:var(--c-slate);background:var(--c-white);box-shadow:var(--sh);')
html = html.replace('.cs-title{font-family:var(--f-display);font-size:1.7rem;font-weight:700;color:var(--c-white);', '.cs-title{font-family:var(--f-display);font-size:1.7rem;font-weight:700;color:var(--c-carbon);')
html = html.replace('.cs-desc{color:rgba(255,255,255,.7);font-size:1rem;margin-bottom:24px}', '.cs-desc{color:var(--c-smoke);font-size:1rem;margin-bottom:24px}')
html = html.replace('.cs-icon{width:56px;height:56px;background:var(--c-steel);', '.cs-icon{width:56px;height:56px;background:var(--c-ice);')
html = html.replace('.cs-icon svg{width:28px;height:28px;stroke:var(--c-orange);', '.cs-icon svg{width:28px;height:28px;stroke:var(--c-slate);')

# Fix Flota cards
html = html.replace('.card-flota{background:var(--c-steel);', '.card-flota{background:var(--c-white);box-shadow:var(--sh2);border:1px solid var(--c-mist);')
html = html.replace('.cf-body{padding:24px;border-top:2px solid var(--c-carbon)}', '.cf-body{padding:24px;border-top:1px solid var(--c-mist)}')
html = html.replace('.cf-title{font-family:var(--f-display);font-size:1.6rem;color:var(--c-white)', '.cf-title{font-family:var(--f-display);font-size:1.6rem;color:var(--c-carbon)')
html = html.replace('.cf-specs li{display:flex;align-items:center;gap:8px;color:rgba(255,255,255,.75);', '.cf-specs li{display:flex;align-items:center;gap:8px;color:var(--c-smoke);')
html = html.replace('.cf-specs svg{width:18px;height:18px;stroke:var(--c-orange);', '.cf-specs svg{width:18px;height:18px;stroke:var(--c-slate);')

# Fix Nosotros & Section Titles
html = html.replace('.s-title{font-family:var(--f-display);font-size:3rem;font-weight:700;color:var(--c-white);', '.s-title{font-family:var(--f-display);font-size:3rem;font-weight:700;color:var(--c-carbon);')
html = html.replace('.s-subtitle{color:var(--c-orange);', '.s-subtitle{color:var(--c-slate);')
html = html.replace('.n-text{color:rgba(255,255,255,.8);', '.n-text{color:var(--c-smoke);')
html = html.replace('background:var(--c-black)', 'background:var(--c-ice)')
html = html.replace('background:var(--c-carbon)', 'background:var(--c-white)')
html = html.replace('background:var(--c-steel)', 'background:var(--c-fog)')

# Fix Footer & Contacto backgrounds
# Because we replaced carbon and black globally, footer might be ice/white now. Let's ensure footer is dark blue
html = re.sub(r'\.site-footer\{[^\}]+\}', '.site-footer{background:var(--c-iron);color:var(--c-mist);padding:60px 0 20px;border-top:4px solid var(--c-slate);}', html)
html = html.replace('.sf-title{font-family:var(--f-display);font-size:1.4rem;color:var(--c-white);', '.sf-title{font-family:var(--f-display);font-size:1.4rem;color:var(--c-white);')
html = html.replace('.sf-links a{color:rgba(255,255,255,.6);', '.sf-links a{color:rgba(255,255,255,.8);')
html = html.replace('.sf-links a:hover{color:var(--c-orange);', '.sf-links a:hover{color:var(--c-orange);')

# Fix Cta & Contact background
html = html.replace('.s-contacto{background:var(--c-black);', '.s-contacto{background:var(--c-ice);')
html = html.replace('.sc-box{background:var(--c-carbon);', '.sc-box{background:var(--c-white);box-shadow:var(--sh);')
html = html.replace('.sc-box h3{font-family:var(--f-display);font-size:2rem;color:var(--c-white);', '.sc-box h3{font-family:var(--f-display);font-size:2rem;color:var(--c-carbon);')
html = html.replace('.sc-info li{display:flex;align-items:flex-start;gap:16px;color:rgba(255,255,255,.8);', '.sc-info li{display:flex;align-items:flex-start;gap:16px;color:var(--c-smoke);')
html = html.replace('.sc-info svg{width:24px;height:24px;stroke:var(--c-orange);', '.sc-info svg{width:24px;height:24px;stroke:var(--c-slate);')
html = html.replace('.frm-input{width:100%;background:rgba(255,255,255,.03);border:1px solid rgba(255,255,255,.1);', '.frm-input{width:100%;background:var(--c-white);border:1px solid var(--c-mist);')
html = html.replace('.frm-input:focus{border-color:var(--c-orange);', '.frm-input:focus{border-color:var(--c-slate);')

# Save
with open('transportes-leydi (4).html', 'w', encoding='utf-8') as f:
    f.write(html)
