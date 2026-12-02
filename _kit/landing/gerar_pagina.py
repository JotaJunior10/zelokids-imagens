"""Landing ZeloKids — Protetor de Quina e Borda em Rolo.
uso: python3 gerar_pagina.py            -> RASCUNHO (imagens locais) + PREVIA (base64, form falso)
     python3 gerar_pagina.py --final    -> FINAL (IMG_URL), exige todas as URLs
"""
import sys, json, base64, html, re, os
D = os.path.dirname(os.path.abspath(__file__))
VER = 'v2'
SLUG = 'protetor-de-quina-rolo'
P = 'protetor-de-quina-landing-'
ARQ = {
 'abertura': P+'01-abertura-bebe-engatinhando.webp',
 'semcom':   P+'02-quina-dura-vira-macia.webp',
 'zoom':     P+'03-espuma-na-quina-zoom.webp',
 'cores':    P+'04-cinco-cores.webp',
 'instalar': P+'05-instalar-cortar-colar-pronto.webp',
 'onde':     P+'06-onde-usar-estante.webp',
 'fecho':    P+'07-crianca-brincando-mesa.webp',
 'rolo':     P+'08-rolo-bege.webp',
}
ALT = {
 'abertura': 'Bebê sorrindo engatinhando perto de mesa com protetor de quina para bebê na borda bege',
 'semcom':   'Mão de bebê em quina de madeira exposta que vira quina coberta por protetor de quina de mesa bege',
 'zoom':     'Close do protetor de borda de espuma preta contornando a quina de uma mesa de mármore',
 'cores':    'Quatro rolos de protetor de quina em rolo empilhados nas cores bege, branco, rosa e preto',
 'instalar': 'Passo a passo: cortar o rolo com tesoura, colar a borda no rack e quina rosa da cômoda pronta',
 'onde':     'Bebê de pé apoiado em estante do quarto com protetor de canto cinza na borda e na quina',
 'fecho':    'Criança brincando com blocos no tapete ao lado de mesa com protetor de quina de espuma cinza',
 'rolo':     'Rolo de protetor de quina de espuma bege de 2 metros sobre fundo branco',
}
BASE = 'https://raw.githubusercontent.com/JotaJunior10/zelokids-imagens/a895c402425d65bab8f0203d542439818b3a451a/protetor-quina-rolo/landing/'  # conferidas 200 image/webp, tamanho = local (02/12)
IMG_URL = {k: BASE + v for k, v in ARQ.items()}
VIDEO = 'https://www.youtube.com/embed/K5-G_ZIz5cI'
CTA = 'COMPRAR PROTETOR DE QUINA'

FINAL = '--final' in sys.argv
def src(k, modo):
    if modo == 'final': return IMG_URL[k]
    if modo == 'previa': return 'data:image/webp;base64,' + base64.b64encode(open(os.path.join(D,'final',ARQ[k]),'rb').read()).decode()
    return 'final/' + ARQ[k]

# --- estilos ---
BTN='#10AC61'; BTN_SOMBRA='#0b8049'; ROXO='#5C54E9'; VERDE='#BAE150'; TV='#3b34b8'; TXT='#1A1A1A'; LAV='#F6F5FF'
FT="font-family:'Capriola',Arial,sans-serif"
FR="font-family:'Rubik',Arial,sans-serif"
TIT=f"{FT};font-weight:400;font-size:clamp(28px,3.6vw,46px);line-height:1.15;color:{ROXO};margin:0 0 18px 0;letter-spacing:0"
CORPO=f"{FR};font-weight:400;font-size:clamp(19px,1.8vw,24px);line-height:1.55;color:{TXT};margin:0"
FIO=f"border:0;border-top:3px solid {VERDE};width:56px;margin:0 0 22px 0;height:0"
SEC="padding:clamp(40px,7vw,104px) clamp(18px,5vw,64px);margin:0"
ROW="display:flex;flex-wrap:wrap;align-items:center;gap:clamp(24px,4vw,64px);max-width:1180px;margin:0 auto"
CARD="border-radius:20px;overflow:hidden;line-height:0;box-shadow:0 10px 30px rgba(60,50,160,.12)"
IMGS="width:100%;height:auto;display:block;border-radius:20px"
def dest(t, cor=ROXO):  # palavra em destaque: marca-texto verde
    return re.sub(r'\*\*(.+?)\*\*', lambda m: f'<strong style="font-weight:600;color:{cor};background:linear-gradient(transparent 60%,{VERDE}aa 60%);padding:0 2px">{m.group(1)}</strong>', t)
def foto(k, modo, extra=''):
    return f'<div class="zk-foto" style="{CARD}{extra}"><img src="{src(k,modo)}" alt="{ALT[k]}" width="960" height="1200" style="{IMGS}"></div>'
def cap(titulo, texto, k, modo, fundo='#ffffff', inverte=False, extra_txt=''):
    t = f'<div class="zk-txt" style="flex:1 1 300px;min-width:260px"><h2 class="zk-tit" style="{TIT}">{titulo}</h2><hr style="{FIO}"><p style="{CORPO}">{dest(texto)}</p>{extra_txt}</div>'
    f = f'<div class="zk-fig" style="flex:1 1 300px;max-width:clamp(280px,80vw,480px);margin:0 auto">{foto(k,modo)}</div>'
    corpo = (f+t) if inverte else (t+f)
    return f'<div class="zk-sec" style="background:{fundo};{SEC}"><div class="zk-row" style="{ROW}">{corpo}</div></div>'
def chip(t, bg='#ffffff', cor=ROXO, borda=ROXO):
    return f'<span style="display:inline-block;{FR};font-weight:500;font-size:clamp(15px,1.3vw,17px);color:{cor};background:{bg};border:2px solid {borda};border-radius:30px;padding:8px 18px;margin:5px 4px;line-height:1.3">{t}</span>'
def btn(cls='zk-comprar'):
    return (f'<a href="#" class="{cls}" style="display:block;width:100%;max-width:440px;box-sizing:border-box;white-space:nowrap;{FR};font-weight:700;font-size:clamp(14px,3.7vw,16px);letter-spacing:1px;color:#ffffff;background:{BTN};'
            f'border-radius:40px;padding:17px 20px;text-decoration:none;box-shadow:0 5px 0 {BTN_SOMBRA};transition:transform .2s ease;line-height:22px;text-align:center">{CTA}</a>')

def pagina(modo):
    faq = json.load(open(os.path.join(D,'faq.json'),encoding='utf-8'))
    h = []
    h.append('<link href="https://fonts.googleapis.com/css2?family=Capriola&family=Rubik:wght@400;500;600;700&display=swap" rel="stylesheet">')
    h.append(f'<div id="zk-landing" style="margin:0 -16px;width:calc(100% + 32px);max-width:none;overflow:hidden;background:#ffffff;{FR};color:{TXT}">')
    # faixa topo
    h.append(f'<div style="background:{ROXO};padding:14px 16px;text-align:center;margin:0"><p style="{FR};font-weight:600;font-size:clamp(14px,1.3vw,17px);letter-spacing:1px;color:#ffffff;margin:0;line-height:1.4">33% OFF · De R$ 119,90 por <span style="color:{VERDE}">R$ 79,90</span> · 3x sem juros · 5 cores</p></div>')
    # 1 abertura
    h.append(cap('Protetor de quina macio',
        'O protetor de quina em rolo de espuma cobre a quina e a **borda inteira** da mesa. A batida do bebê encontra espuma macia, não madeira dura.',
        'abertura', modo, fundo='#ffffff'))
    # 2 bloco roxo sem/com
    nums = ''.join(f'<div style="flex:1 1 80px;text-align:left"><p style="{FT};font-size:clamp(32px,4vw,56px);line-height:1;color:#ffffff;margin:0 0 6px 0;white-space:nowrap">{n}</p><p style="{FR};font-weight:500;font-size:clamp(13px,1.05vw,15px);letter-spacing:1px;text-transform:uppercase;color:#ffffff;margin:0">{l}</p></div>'
                   for n,l in [('2 m','de rolo'),('24 mm','de largura'),('8 mm','de espuma')])
    txt_roxo = re.sub(r'\*\*(.+?)\*\*', lambda m: f'<strong style="font-weight:600;color:{TV};background:{VERDE};padding:0 8px;border-radius:8px">{m.group(1)}</strong>',
        'Quando o bebê engatinha e começa a andar, a quina da mesa fica na altura da cabeça dele. Com o rolo de espuma, a **quina dura vira macia**.')
    h.append(f'<div class="zk-sec zk-roxo" style="background:{ROXO};{SEC}"><div class="zk-row" style="{ROW}">'
             f'<div class="zk-fig" style="flex:1 1 300px;max-width:clamp(280px,80vw,480px);margin:0 auto">{foto("semcom",modo)}</div>'
             f'<div class="zk-txt" style="flex:1 1 300px;min-width:260px"><h2 class="zk-tit" style="{TIT};color:#ffffff">A quina na altura dele</h2><hr style="{FIO}">'
             f'<p class="zk-ptxt" style="{CORPO};color:#ffffff">{txt_roxo}</p>'
             f'<div class="zk-nums" style="display:flex;flex-wrap:wrap;gap:18px;margin-top:30px">{nums}</div></div></div></div>')
    # 3 de perto (par)
    leg = lambda t: f'<p class="zk-leg" style="{FR};font-weight:600;font-size:clamp(13px,1.1vw,15px);letter-spacing:2px;text-transform:uppercase;color:{ROXO};margin:14px 0 0 0;text-align:center;line-height:1.4">{t}</p>'
    h.append(f'<div style="background:{LAV};{SEC}"><div style="max-width:1180px;margin:0 auto">'
             f'<div style="text-align:center;max-width:760px;margin:0 auto 36px auto"><h2 class="zk-tit" style="{TIT}">De perto</h2><hr style="{FIO};margin:0 auto 22px auto">'
             f'<p style="{CORPO}">{dest("A espuma NBR de alta densidade é macia, resistente e **absorve o impacto**. O perfil curvo abraça a borda e contorna a quina, com a fita por dentro.")}</p></div>'
             f'<div class="zk-par" style="display:flex;flex-wrap:wrap;gap:clamp(18px,3vw,36px);justify-content:center">'
             f'<div style="flex:1 1 280px;max-width:460px">{foto("zoom",modo)}{leg("Espuma que amortece a batida")}</div>'
             f'<div style="flex:1 1 280px;max-width:460px">{foto("cores",modo)}{leg("Bege, branco, rosa, cinza e preto")}</div>'
             f'</div></div></div>')
    # 4 instalar (sequência + passos)
    passos = ''.join(f'<div style="display:flex;align-items:center;gap:14px;margin:0 0 14px 0"><span style="flex:0 0 auto;width:40px;height:40px;border-radius:50%;background:{VERDE};color:{TV};{FT};font-size:19px;line-height:40px;text-align:center;display:inline-block">{i}</span><span style="{FR};font-weight:500;font-size:clamp(17px,1.6vw,21px);color:{TXT};line-height:1.4">{t}</span></div>'
                     for i,t in enumerate(['Limpe a superfície e corte na medida','Cole a fita por dentro e pressione','Pronto: a quina já está macia'],1))
    h.append(cap('Fácil de instalar',
        'Corte o rolo com tesoura, cole a fita dupla face e pressione na borda. Tudo **sem ferramenta**.',
        'instalar', modo, fundo='#ffffff', inverte=True, extra_txt=f'<div style="margin-top:26px">{passos}</div>'))
    # 5 onde usar
    h.append(cap('Onde usar',
        'Mesas, racks, balcões, camas e estantes ganham um protetor de canto macio. Cola em **madeira, vidro, metal e mármore**.',
        'onde', modo, fundo=LAV))
    # 6 fechamento
    chips = ''.join(chip(t) for t in ['Espuma NBR macia','2 m por rolo','Fita dupla face inclusa'])
    h.append(f'<div style="background:#ffffff;{SEC}"><div style="max-width:820px;margin:0 auto;text-align:center">'
             f'<h2 class="zk-tit" style="{TIT}">Brincar com tranquilidade</h2><hr style="{FIO};margin:0 auto 22px auto">'
             f'<p style="{CORPO}">{dest("Cada batida na quina encontra espuma macia. Mais espaço para o bebê **explorar a casa** e mais tranquilidade para a família.")}</p>'
             f'<div style="margin:22px 0 34px 0">{chips}</div>'
             f'<div class="zk-fig" style="max-width:clamp(280px,84vw,560px);margin:0 auto">{foto("fecho",modo)}</div></div></div>')
    # 7 oferta
    cores = ''.join(chip(t, bg='#ffffff', cor=ROXO, borda='#d9d6ff') for t in ['Bege','Branco','Rosa','Cinza','Preto'])
    h.append(f'<div class="zk-sec" style="background:{LAV};{SEC}"><div class="zk-row zk-oferta" style="{ROW};background:#ffffff;border-radius:28px;padding:clamp(24px,4vw,48px);box-shadow:0 14px 40px rgba(60,50,160,.12)">'
             f'<div class="zk-of-img" style="flex:1 1 260px;max-width:380px;margin:0 auto">{foto("rolo",modo)}</div>'
             f'<div style="flex:1 1 300px;min-width:260px;text-align:left">'
             f'<h2 class="zk-tit" style="{TIT}">Escolha sua cor</h2>'
             f'<div class="zk-of-top" style="display:flex;align-items:center;gap:14px">'
             f'<img class="zk-mini" src="{src("rolo",modo)}" alt="{ALT["rolo"]}" width="88" height="88" style="display:none;width:88px;height:88px;flex:0 0 88px;border-radius:14px;object-fit:cover;background:#ffffff">'
             f'<div><p style="{FR};font-size:clamp(17px,1.5vw,20px);color:#6b6b80;margin:0 0 4px 0;line-height:1.4">De <del style="color:#6b6b80">R$ 119,90</del> por</p>'
             f'<p style="{FT};font-size:clamp(40px,5vw,64px);line-height:1.05;color:{ROXO};margin:0 0 8px 0">R$ 79,90 <span style="display:inline-block;vertical-align:middle;{FR};font-weight:700;font-size:16px;letter-spacing:1px;color:{TV};background:{VERDE};border-radius:20px;padding:6px 14px">33% OFF</span></p></div></div>'
             f'<p style="{FR};font-weight:500;font-size:clamp(17px,1.5vw,20px);color:{TXT};margin:0 0 18px 0;line-height:1.4">em 3x de R$ 26,63 sem juros</p>'
             f'<div style="margin:0 0 24px -4px">{cores}</div>{btn()}</div></div></div>')
    # 8 especificações
    li = lambda t: f'<li style="{FR};font-size:clamp(17px,1.6vw,21px);color:{TXT};line-height:1.5;margin:0 0 10px 0;padding:0">{t}</li>'
    def card(t, itens):
        return (f'<div class="zk-card" style="flex:1 1 280px;max-width:480px;background:#ffffff;border:2px solid #e4e1ff;border-radius:22px;padding:clamp(22px,2.4vw,34px) clamp(22px,2.6vw,38px)">'
                f'<p style="{FR};font-weight:700;font-size:clamp(12px,1.15vw,16px);letter-spacing:2px;text-transform:uppercase;color:{ROXO};margin:0 0 16px 0">{t}</p>'
                f'<ul style="margin:0;padding:0 0 0 20px;color:{TXT}">{"".join(li(x) for x in itens)}</ul></div>')
    h.append(f'<div style="background:#ffffff;{SEC}"><div style="max-width:1000px;margin:0 auto">'
             f'<h2 class="zk-tit" style="{TIT};text-align:center">Especificações</h2><hr style="{FIO};margin:0 auto 30px auto">'
             f'<div class="zk-specs" style="display:flex;flex-wrap:wrap;gap:24px;justify-content:center">'
             + card('O protetor', ['Espuma NBR de alta densidade, macia e resistente','2 m de comprimento, 24 mm de largura e 8 mm de espessura','Cores: bege, branco, rosa, cinza e preto','Cola em madeira, vidro, metal e mármore'])
             + card('Na embalagem', ['1 rolo de protetor de quina e borda (2 m)','1 fita dupla face (4 m)'])
             + '</div></div></div>')
    # 9 FAQ
    itens = ''.join(
        f'<details style="border-bottom:1px solid #e4e1ff;padding:0;margin:0"><summary style="display:flex;align-items:center;justify-content:flex-start;gap:14px;cursor:pointer;list-style:none;padding:20px 4px;{FR};font-weight:500;font-size:clamp(18px,1.7vw,22px);color:{TXT};line-height:1.4">'
        f'<span class="zk-seta" style="flex:0 0 auto;font-size:13px;line-height:1;color:{ROXO};display:inline-block;transition:transform .2s ease">&#9654;</span><span style="color:{TXT}">{html.escape(q)}</span></summary>'
        f'<p style="{FR};font-size:clamp(17px,1.6vw,20px);line-height:1.55;color:#333333;margin:0;padding:0 4px 22px 31px">{html.escape(a)}</p></details>'
        for q,a in faq)
    h.append(f'<div style="background:{LAV};{SEC}"><div style="max-width:860px;margin:0 auto">'
             f'<h2 class="zk-tit" style="{TIT};text-align:center">Perguntas frequentes</h2><hr style="{FIO};margin:0 auto 26px auto">{itens}</div></div>')
    # 10 vídeo
    h.append(f'<div style="background:#ffffff;{SEC}"><div style="max-width:860px;margin:0 auto">'
             f'<h2 class="zk-tit" style="{TIT};text-align:center">Conheça a ZeloKids</h2><hr style="{FIO};margin:0 auto 26px auto">'
             f'<div class="zk-foto" style="{CARD}"><div class="zk-video" style="position:relative;width:100%;height:0;padding-bottom:56.25%;overflow:hidden">'
             f'<iframe width="100%" height="100%" src="{VIDEO}" title="Conheça a ZeloKids" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen style="position:absolute;top:0;left:0;width:100%;height:100%;border:0"></iframe></div></div></div></div>')
    # barra fixa + script
    h.append(f'<div id="zk-barra" style="position:fixed;left:0;right:0;bottom:14px;z-index:9999;display:flex;justify-content:center;padding:0 16px;pointer-events:none;opacity:0;transform:translateY(20px);transition:opacity .3s ease,transform .3s ease">'
             f'<a href="#" style="display:block;width:100%;max-width:440px;min-height:56px;box-sizing:border-box;white-space:nowrap;{FR};font-weight:700;font-size:clamp(14px,3.7vw,16px);letter-spacing:1px;line-height:22px;padding:17px 16px;color:#ffffff;background:{BTN};border-radius:40px;text-align:center;text-decoration:none;box-shadow:0 6px 18px rgba(40,30,120,.28);pointer-events:auto;transition:transform .2s ease">{CTA}</a></div>')
    h.append('<script>' + open(os.path.join(D,'zk.js'),encoding='utf-8').read() + '</script>')
    h.append('</div>')
    ld = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}
    h.append('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>')
    return '\n'.join(h)

def checar(s):
    erros = []
    if '<style' in s: erros.append('<style> no HTML')
    if re.search(r'@media', s.split('<script>')[0]): erros.append('@media fora do script')
    if '[' in re.sub(r'<script.*?</script>','',s,flags=re.S): erros.append('colchete no HTML')
    body = re.sub(r'<script.*?</script>','',s,flags=re.S)
    for m in re.finditer(r'<(p|span|h2|summary|li|del|strong|a)\b([^>]*)>([^<]*)', body):
        if m.group(3).strip() and 'color' not in m.group(2):
            erros.append('sem color: ' + m.group(0)[:80])
    for m in re.finditer(r'<(div|span|p)\b[^>]*>\s*</\1>', body):
        erros.append('vazio: ' + m.group(0)[:80])
    return erros

if __name__ == '__main__':
    if FINAL:
        falta = [k for k in ARQ if k not in IMG_URL]
        if falta: sys.exit('FALTAM URLs: ' + ', '.join(falta))
        s = pagina('final'); out = f'{SLUG}-codigo-nuvemshop-FINAL.html'
    else:
        s = pagina('rascunho'); out = f'{SLUG}-RASCUNHO.html'
    open(os.path.join(D,out),'w',encoding='utf-8').write(s)
    print(out, len(s)//1024, 'KB'); e = checar(s); print('CHECAGEM:', 'OK' if not e else e)
    if not FINAL:
        form = ('<form id="product_form" class="js-product-form" action="#" onsubmit="alert(\'Prévia: aqui o produto iria para o carrinho\');return false" style="max-width:440px;margin:24px auto;padding:20px;border:2px dashed #ccc;font-family:Arial;text-align:center">'
                f'<p style="margin:0 0 10px 0;color:#666">PRÉVIA {VER} · aqui fica o topo do produto na loja (fotos, preço, cor)</p>'
                '<input type="submit" class="js-addtocart" value="Comprar (botão da loja)" style="padding:12px 30px"></form>')
        prev = ('<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Prévia ' + VER + ' — Protetor de Quina</title></head>'
                '<body style="margin:0;background:#fff"><div style="max-width:1200px;margin:0 auto;padding:0 16px">' + form +
                '<div class="product-description" style="padding:0 16px">' + pagina('previa') + '</div></div></body></html>')
        po = f'{SLUG}-PREVIA-{VER}.html'
        open(os.path.join(D,po),'w',encoding='utf-8').write(prev); print(po, len(prev)//1024, 'KB')
