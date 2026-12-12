#!/usr/bin/env python3
"""Generatore grafiche 1080x1350 (4:5) per i post social.
Uso: python3 tools/genera.py spec.json   (poi: node tools/shot.js nome.html nome.png)
spec.json: {"name","theme":"sw|op","brand","sub","pill","head" (con <span>evidenza</span>),
 "cta","url","photo":"foto/xxx.jpg" (opzionale: foto prodotto), "scene":"laptop|register|..." (se senza foto),
 "rows":[["Etichetta","g|y|b|l"],...] (per scene laptop)}
Scrive <name>.html e <name>.png in tools/out/."""
import sys,json,os
def laptop(rows):
    out='''<g filter="url(#sh)"><rect x="190" y="40" width="700" height="440" rx="26" fill="#0a1d38"/>
<rect x="210" y="60" width="660" height="400" rx="14" fill="url(#scr)"/><rect x="210" y="60" width="660" height="56" rx="14" fill="#13315c"/><rect x="210" y="100" width="660" height="16" fill="#13315c"/>
<circle cx="240" cy="88" r="8" fill="#ff6b6b"/><circle cx="268" cy="88" r="8" fill="#ffd166"/><circle cx="296" cy="88" r="8" fill="#06d6a0"/><rect x="340" y="76" width="300" height="24" rx="12" fill="#2a4d7c"/>
<g font-family="DejaVu Sans" font-size="20" font-weight="700">'''
    y=140
    cols={'g':('#06d6a0','#053b2e'),'y':('#ffd166','#5a4300'),'b':('#8ecae6','#0b2545'),'l':('#b8f2e6','#053b2e')}
    for lab,c in rows:
        f,t=cols[c]
        out+=f'<rect x="236" y="{y}" width="608" height="62" rx="12" fill="#fff"/><rect x="256" y="{y+20}" width="{150+len(lab)*7}" height="14" rx="7" fill="#c3d3e6"/><rect x="256" y="{y+42}" width="110" height="10" rx="5" fill="#dde7f2"/><rect x="640" y="{y+12}" width="184" height="38" rx="19" fill="{f}"/><text x="732" y="{y+38}" text-anchor="middle" fill="{t}">{lab}</text>'
        y+=76
    out+='</g><path d="M120 500 H960 L930 540 H150 Z" fill="#9db4cf"/><rect x="470" y="500" width="140" height="10" rx="5" fill="#7a93b3"/></g>'
    return out
ENV='''<g filter="url(#sh)" transform="rotate(-12 110 330)"><rect x="30" y="250" width="230" height="156" rx="16" fill="#fff"/><path d="M30 262 L145 345 L260 262" fill="none" stroke="#9db4cf" stroke-width="6" stroke-linejoin="round"/><rect x="198" y="270" width="46" height="54" rx="6" fill="ACC"/><rect x="206" y="278" width="30" height="38" rx="3" fill="#fff" opacity=".6"/></g>'''
CHECK='''<g filter="url(#sh)"><circle cx="930" cy="110" r="84" fill="#06d6a0"/><path d="M890 112 L920 142 L972 80" fill="none" stroke="#fff" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/></g>'''
PRINTER='''<g filter="url(#sh)" transform="translate(800 380)"><rect x="40" y="0" width="150" height="70" rx="8" fill="#fff"/><rect x="0" y="60" width="230" height="110" rx="22" fill="#e8f1fa"/><rect x="0" y="60" width="230" height="40" rx="20" fill="#2a4d7c"/><rect x="45" y="130" width="140" height="90" rx="8" fill="#fff"/><rect x="62" y="150" width="106" height="8" rx="4" fill="#c3d3e6"/><rect x="62" y="170" width="80" height="8" rx="4" fill="#c3d3e6"/><circle cx="200" cy="82" r="8" fill="#06d6a0"/></g>'''
BARCODE='''<g filter="url(#sh)" transform="translate(40 470) rotate(6)"><rect x="0" y="0" width="250" height="140" rx="16" fill="#fff"/><g fill="#0b2545"><rect x="26" y="26" width="6" height="70"/><rect x="40" y="26" width="12" height="70"/><rect x="60" y="26" width="5" height="70"/><rect x="73" y="26" width="10" height="70"/><rect x="91" y="26" width="6" height="70"/><rect x="105" y="26" width="14" height="70"/><rect x="127" y="26" width="5" height="70"/><rect x="140" y="26" width="9" height="70"/><rect x="157" y="26" width="12" height="70"/><rect x="177" y="26" width="5" height="70"/><rect x="190" y="26" width="10" height="70"/><rect x="208" y="26" width="6" height="70"/></g><rect x="26" y="108" width="140" height="10" rx="5" fill="#c3d3e6"/></g>'''
PHONE='''<g filter="url(#sh)" transform="translate(790 330) rotate(5)"><rect x="0" y="0" width="200" height="340" rx="34" fill="#0a1d38"/><rect x="12" y="14" width="176" height="312" rx="24" fill="#eef5fb"/><rect x="12" y="14" width="176" height="60" rx="24" fill="#13315c"/><rect x="12" y="50" width="176" height="24" fill="#13315c"/>
<rect x="28" y="92" width="144" height="120" rx="14" fill="#cfe3f3"/><path d="M28 170 L80 130 L120 160 L172 110 L172 198 Q172 212 158 212 L42 212 Q28 212 28 198Z" fill="#a9cbe6"/><path d="M100 104 a22 22 0 1 1 0.1 0 Z" fill="#ef476f" transform="translate(0 6)"/><circle cx="100" cy="124" r="8" fill="#fff"/>
<rect x="28" y="228" width="144" height="44" rx="22" fill="#06d6a0"/><text x="100" y="257" text-anchor="middle" font-family="DejaVu Sans" font-size="20" font-weight="700" fill="#053b2e">Consegnato</text><rect x="28" y="284" width="100" height="10" rx="5" fill="#c3d3e6"/></g>'''
CLOUD='''<g filter="url(#sh)"><path d="M770 150 a70 70 0 0 1 130 -30 a60 60 0 0 1 20 118 H800 a50 50 0 0 1 -30 -88Z" fill="#fff"/><path d="M820 200 L850 230 L905 170" fill="none" stroke="#06d6a0" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/></g>'''
REGISTER='''<g filter="url(#sh)"><rect x="250" y="250" width="500" height="240" rx="28" fill="#e8f1fa"/><rect x="250" y="250" width="500" height="64" rx="28" fill="#2a4d7c"/><rect x="320" y="60" width="360" height="200" rx="22" fill="#0a1d38"/><rect x="338" y="78" width="324" height="164" rx="12" fill="#eaf7f2"/><text x="650" y="150" text-anchor="end" font-family="DejaVu Sans" font-size="60" font-weight="800" fill="#0b3d3e">12,50</text><rect x="360" y="176" width="180" height="12" rx="6" fill="#b7d9cf"/><rect x="360" y="200" width="120" height="12" rx="6" fill="#b7d9cf"/>
<g fill="#fff">'''+''.join(f'<rect x="{290+c*84}" y="{340+r*52}" width="70" height="40" rx="10"/>' for r in range(2) for c in range(5))+'''</g><rect x="610" y="392" width="124" height="40" rx="10" fill="#2a9d8f"/><path d="M200 520 H800 L770 548 H230Z" fill="#8fb6ad"/></g>'''
RECEIPT='''<g filter="url(#sh)" transform="translate(790 300) rotate(6)"><path d="M0 0 H210 V330 L182 312 L154 330 L126 312 L98 330 L70 312 L42 330 L14 312 L0 330Z" fill="#fff"/><g fill="#c3d3e6"><rect x="24" y="30" width="120" height="12" rx="6"/><rect x="24" y="64" width="160" height="10" rx="5"/><rect x="24" y="90" width="140" height="10" rx="5"/><rect x="24" y="116" width="150" height="10" rx="5"/></g><rect x="24" y="170" width="162" height="2" fill="#c3d3e6"/><text x="24" y="226" font-family="DejaVu Sans" font-size="22" font-weight="800" fill="#0b3d3e">TOT.</text><text x="186" y="226" text-anchor="end" font-family="DejaVu Sans" font-size="24" font-weight="800" fill="#0b3d3e">12,50</text></g>'''
STAMP='''<g filter="url(#sh)" transform="translate(40 470) rotate(-7)"><rect x="0" y="0" width="230" height="150" rx="14" fill="#fff"/><rect x="18" y="18" width="194" height="114" rx="8" fill="none" stroke="#2a9d8f" stroke-width="5" stroke-dasharray="10 6"/><text x="115" y="70" text-anchor="middle" font-family="DejaVu Sans" font-size="24" font-weight="800" fill="#0b3d3e">MARCA DA</text><text x="115" y="104" text-anchor="middle" font-family="DejaVu Sans" font-size="30" font-weight="800" fill="#2a9d8f">BOLLO</text></g>'''
EXTRA={'amber':('#3b1d0b','#6b2e0e','#c2571a','#ffd29a'),'violet':('#24104a','#3b1d7a','#6a3fd1','#d2c0ff'),'green':('#0b3d1f','#0f5a2d','#1f9a52','#b6f0c8'),'crimson':('#3d0b17','#6b1024','#c22a46','#ffc2cc')}
LAYCSS={'A':'','B':'.brand{top:40px;font-size:64px}.sub{top:120px;font-size:30px}svg.scene{top:170px}.pill{top:790px}h1{top:858px;font-size:64px}',
'C':'body{background:#f3f7fb;color:@A}.blob{display:none}.brand{color:@A}.sub{color:@C}.pill{background:@A;color:#fff}h1{color:@A}h1 span{color:@C}.cta{background:@A;color:#fff}.cta span{color:@ACC}.panel{position:absolute;left:40px;top:520px;width:1000px;height:640px;border-radius:48px;background:linear-gradient(160deg,@A,@C)}',
'D':'.brand{left:0;right:0;text-align:center;font-size:96px}.sub{text-align:center}.pill{left:50%;transform:translateX(-50%);white-space:nowrap}h1{text-align:center;font-size:64px}'}
QUIZ='''<g filter="url(#sh)"><rect x="160" y="40" width="760" height="500" rx="26" fill="#fff"/><rect x="160" y="40" width="760" height="70" rx="26" fill="#1c1c4a"/><rect x="160" y="84" width="760" height="26" fill="#1c1c4a"/><text x="200" y="88" font-family="DejaVu Sans" font-size="26" font-weight="700" fill="#fff">Corso - Modulo 3</text><rect x="200" y="140" width="680" height="16" rx="8" fill="#e3e8f2"/><rect x="200" y="140" width="430" height="16" rx="8" fill="#06d6a0"/><rect x="200" y="184" width="520" height="16" rx="8" fill="#c3d3e6"/><rect x="200" y="214" width="380" height="12" rx="6" fill="#dde7f2"/>
<rect x="200" y="256" width="680" height="62" rx="16" fill="#f1f4fa"/><circle cx="236" cy="287" r="13" fill="none" stroke="#9db4cf" stroke-width="4"/><rect x="270" y="281" width="300" height="12" rx="6" fill="#c3d3e6"/>
<rect x="200" y="332" width="680" height="62" rx="16" fill="#d6f7ec" stroke="#06d6a0" stroke-width="4"/><circle cx="236" cy="363" r="13" fill="#06d6a0"/><path d="M229 363 l5 6 l10 -12" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/><rect x="270" y="357" width="340" height="12" rx="6" fill="#7fc9b0"/>
<rect x="200" y="408" width="680" height="62" rx="16" fill="#f1f4fa"/><circle cx="236" cy="439" r="13" fill="none" stroke="#9db4cf" stroke-width="4"/><rect x="270" y="433" width="250" height="12" rx="6" fill="#c3d3e6"/></g>
<g filter="url(#sh)"><circle cx="900" cy="500" r="82" fill="#06d6a0"/><text x="900" y="518" text-anchor="middle" font-family="DejaVu Sans" font-size="52" font-weight="800" fill="#fff">9/10</text></g>
<g filter="url(#sh)"><rect x="40" y="400" width="270" height="120" rx="26" fill="#fff"/><circle cx="86" cy="446" r="22" fill="ACC"/><rect x="124" y="430" width="150" height="12" rx="6" fill="#c3d3e6"/><rect x="124" y="454" width="110" height="12" rx="6" fill="#dde7f2"/><rect x="66" y="486" width="200" height="12" rx="6" fill="#dde7f2"/></g>'''
MAP='''<g filter="url(#sh)"><rect x="100" y="30" width="880" height="530" rx="34" fill="#dce9f5"/><g stroke="#fff" stroke-width="14" stroke-linecap="round" fill="none"><path d="M140 200 H940"/><path d="M140 380 H940"/><path d="M340 60 V540"/><path d="M700 60 V540"/><path d="M140 520 L520 60"/></g><path d="M200 500 C330 430 380 330 520 330 S720 200 860 130" fill="none" stroke="#1d5b8f" stroke-width="12" stroke-dasharray="26 16" stroke-linecap="round"/><circle cx="200" cy="500" r="22" fill="#06d6a0" stroke="#fff" stroke-width="8"/><path d="M860 60 a50 50 0 0 1 50 50 c0 36 -50 82 -50 82 s-50 -46 -50 -82 a50 50 0 0 1 50 -50z" fill="#ef476f"/><circle cx="860" cy="110" r="18" fill="#fff"/></g>
<g filter="url(#sh)"><rect x="300" y="400" width="470" height="150" rx="26" fill="#fff"/><rect x="332" y="428" width="160" height="14" rx="7" fill="#c3d3e6"/><rect x="332" y="454" width="250" height="12" rx="6" fill="#dde7f2"/><rect x="332" y="490" width="190" height="40" rx="20" fill="#06d6a0"/><text x="427" y="518" text-anchor="middle" font-family="DejaVu Sans" font-size="22" font-weight="700" fill="#053b2e">In consegna</text><g fill="#0b2545" transform="translate(620 424)"><rect x="0" y="0" width="5" height="46"/><rect x="11" y="0" width="9" height="46"/><rect x="26" y="0" width="4" height="46"/><rect x="36" y="0" width="8" height="46"/><rect x="50" y="0" width="5" height="46"/><rect x="60" y="0" width="10" height="46"/><rect x="76" y="0" width="4" height="46"/><rect x="86" y="0" width="8" height="46"/></g></g>'''
CHART='''<g filter="url(#sh)"><rect x="140" y="40" width="800" height="500" rx="28" fill="#fff"/><rect x="180" y="80" width="200" height="18" rx="9" fill="#c3d3e6"/><g><rect x="200" y="330" width="90" height="150" rx="12" fill="#c3d3e6"/><rect x="330" y="260" width="90" height="220" rx="12" fill="ACC"/><rect x="460" y="200" width="90" height="280" rx="12" fill="#06d6a0"/><rect x="590" y="290" width="90" height="190" rx="12" fill="#c3d3e6"/><rect x="720" y="150" width="90" height="330" rx="12" fill="#ffd166"/></g><path d="M240 300 L375 230 L505 170 L635 250 L765 120" fill="none" stroke="#0b2545" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/><rect x="180" y="500" width="720" height="8" rx="4" fill="#e3e8f2"/></g>
<g filter="url(#sh)"><rect x="40" y="380" width="240" height="140" rx="24" fill="#fff"/><text x="70" y="452" font-family="DejaVu Sans" font-size="56" font-weight="800" fill="#0b2545">+24%</text><rect x="70" y="474" width="150" height="12" rx="6" fill="#c3d3e6"/></g>'''
THEMES=THEMES={'op':('#0b2545','#13315c','#1d5b8f','#8ecae6'),'sw':('#0b3d3e','#0f5257','#1f8a8a','#9be3d3')}
def build(name,theme,brand,sub,pill,head,scene,cta,url,layout='A',pal=None):
    a,b,c,acc=EXTRA.get(pal) or THEMES[theme]
    h=f'''<!doctype html><html><head><meta charset="utf-8"><style>*{{box-sizing:border-box;margin:0}}
body{{width:1080px;height:1350px;font-family:"DejaVu Sans","Liberation Sans",Arial,sans-serif;background:linear-gradient(160deg,{a} 0%,{b} 55%,{c} 100%);color:#fff;position:relative;overflow:hidden}}
.blob{{position:absolute;border-radius:50%}}
.brand{{position:absolute;top:60px;left:70px;font-size:84px;font-weight:800}}
.sub{{position:absolute;top:166px;left:70px;right:70px;font-size:34px;color:{acc};font-weight:600;line-height:1.25}}
.pill{{position:absolute;top:268px;left:70px;background:{acc};color:{a};font-weight:800;font-size:24px;letter-spacing:3px;padding:12px 26px;border-radius:40px}}
h1{{position:absolute;top:340px;left:70px;right:70px;font-size:58px;line-height:1.1;font-weight:800}}h1 span{{color:{acc}}}
svg.scene{{position:absolute;top:510px;left:0}}
.cta{{position:absolute;left:70px;right:70px;bottom:60px;height:120px;border-radius:30px;background:#fff;color:{a};display:flex;align-items:center;justify-content:space-between;padding:0 44px}}
.cta b{{font-size:38px}}.cta span{{font-size:30px;color:{c};font-weight:700}}{LAYCSS[layout].replace('@ACC',acc).replace('@A',a).replace('@C',c)}</style></head><body>
<div class="blob" style="width:520px;height:520px;right:-160px;top:380px;background:rgba(255,255,255,.07)"></div>
<div class="blob" style="width:360px;height:360px;left:-120px;top:900px;background:rgba(255,255,255,.06)"></div>
<div class="brand">{brand}</div><div class="sub">{sub}</div><div class="pill">{pill}</div><h1>{head}</h1>
{"<div class=panel></div>" if layout=="C" else ""}<svg class="scene" width="1080" height="700" viewBox="0 0 1080 700"><defs><linearGradient id="scr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4f8fc"/><stop offset="1" stop-color="#e3edf6"/></linearGradient>
<filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="14" stdDeviation="14" flood-color="#000" flood-opacity=".35"/></filter></defs>{scene.replace('ACC',acc)}</svg>
<div class="cta"><b>{cta}</b><span>{url}</span></div></body></html>'''
    open(name+'.html','w').write(h)

def photo_scene(path):
    from PIL import Image,ImageChops
    im=Image.open(path).convert('RGB')
    bg=Image.new('RGB',im.size,(255,255,255))
    diff=ImageChops.difference(im,bg).point(lambda v:255 if v>18 else 0).convert('L')
    box=diff.getbbox() or (0,0)+im.size
    pad=12;box=(max(0,box[0]-pad),max(0,box[1]-pad),min(im.width,box[2]+pad),min(im.height,box[3]+pad))
    im=im.crop(box)
    os.makedirs('tools/out',exist_ok=True)
    out=os.path.abspath('tools/out/_photo.png');im.save(out)
    w,h=im.size;s=min(840/w,520/h);iw,ih=int(w*s),int(h*s)
    cw,ch=iw+60,ih+60;cx=(1080-cw)//2;cy=20+(560-ch)//2
    return f'''<g filter="url(#sh)"><rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="36" fill="#fff"/><clipPath id="cp"><rect x="{cx+30}" y="{cy+30}" width="{iw}" height="{ih}" rx="16"/></clipPath><image href="file://{out}" x="{cx+30}" y="{cy+30}" width="{iw}" height="{ih}" clip-path="url(#cp)"/></g>
<g filter="url(#sh)"><circle cx="{max(110,cx-10)}" cy="{cy+ch-40}" r="64" fill="#06d6a0"/><path d="M{max(110,cx-10)-30} {cy+ch-40} L{max(110,cx-10)-4} {cy+ch-14} L{max(110,cx-10)+36} {cy+ch-64}" fill="none" stroke="#fff" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/></g>'''
if __name__=='__main__':
    sp=json.load(open(sys.argv[1]))
    if sp.get('photo'): scene=photo_scene(sp['photo'])
    else:
        sc=sp.get('scene','laptop')
        if sc=='laptop': scene=laptop([tuple(r) for r in sp['rows']])+ENV+CHECK+PRINTER+BARCODE
        else: scene={'register':REGISTER+RECEIPT+STAMP,'phone':PHONE,'cloud':laptop([tuple(r) for r in sp['rows']])+ENV+CLOUD,'quiz':QUIZ,'map':MAP,'chart':CHART}[sc]
    os.makedirs('tools/out',exist_ok=True)
    os.chdir('tools/out');build(sp['name'],sp['theme'],sp['brand'],sp['sub'],sp['pill'],sp['head'],scene,sp['cta'],sp['url'],sp.get('layout','A'),sp.get('palette'))
    print('ok tools/out/'+sp['name']+'.html')
