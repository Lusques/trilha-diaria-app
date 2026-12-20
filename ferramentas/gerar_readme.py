"""Gera as imagens do README (pasta readme/), no mesmo visual do README do perfil Lusques.

Uso:  python ferramentas/prints.py        (primeiro: prints das telas)
      python ferramentas/gerar_readme.py  (depois: as imagens do README)

Regra do visual: nenhum texto abaixo de 16 px na tela. As imagens são desenhadas
na largura em que o GitHub mostra (846 px) e salvas em 3x.
"""
import html, pathlib, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image

R = pathlib.Path(__file__).resolve().parent.parent
OUT = R / 'readme'
PRINTS = OUT / 'prints'
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
E = html.escape
LARG, MEIA = 846, 415
APK = 'https://github.com/Lusques/trilha-diaria-app/releases/latest'

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;600;700&display=swap');
:root{--bg:#0b1020;--pn:#111933;--pn2:#18224a;--cob:#1640d6;--azul:#4d7cff;--yel:#ffd23f;--txt:#e8ecf8;--mut:#9aa4c7;--lin:#26315c;--amb:#f0a63a}
*{box-sizing:border-box}
html,body{margin:0;background:transparent}
body{font-family:Poppins,system-ui,sans-serif;color:var(--txt);font-size:16px}
.mono{font-family:'JetBrains Mono',monospace}
.card{background:var(--bg);border:2px solid var(--lin);border-radius:18px;padding:26px 28px;position:relative;overflow:hidden}
.grade{position:absolute;inset:0;background-image:linear-gradient(rgba(77,124,255,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(77,124,255,.07) 1px,transparent 1px);background-size:28px 28px;pointer-events:none}
.sec{display:flex;align-items:center;gap:12px;margin:0 0 18px;position:relative}
.sec .n{font:700 16px 'JetBrains Mono';color:var(--yel);border:2px solid var(--yel);border-radius:8px;padding:1px 8px}
.sec h2{margin:0;font-size:26px;font-weight:700;letter-spacing:-.4px}
.sec .dir{margin-left:auto;color:var(--mut);font:16px 'JetBrains Mono'}
.chip{display:inline-flex;align-items:center;gap:8px;background:var(--pn);border:1.5px solid var(--lin);border-radius:999px;padding:6px 14px 6px 11px;font-size:16px;font-weight:500;margin:0 7px 9px 0}
.chip i{width:10px;height:10px;border-radius:50%;display:inline-block}
b{color:#fff;font-weight:600}
.cel{border-radius:30px;background:#05040c;padding:8px;box-shadow:0 0 0 2px #2c3564,8px 8px 0 var(--cob);flex:none}
.cel img{display:block;width:100%;border-radius:23px}
.leg{font-size:17px;font-weight:700;margin-top:16px;text-align:center}
.leg small{display:block;font-size:16px;font-weight:400;color:var(--mut);margin-top:2px;line-height:1.4}
"""


def uri(p):
    return pathlib.Path(p).resolve().as_uri()


def pagina(corpo, largura=LARG):
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body><div style='width:{largura}px'>{corpo}</div></body></html>"


def cel(nome, largura):
    return f"<div class='cel' style='width:{largura}px'><img src='{uri(PRINTS / (nome + '.png'))}'></div>"


def secao(n, titulo, direita=''):
    d = f"<span class='dir'>{E(direita)}</span>" if direita else ''
    return f"<div class='sec'><span class='n'>{n}</span><h2>{E(titulo)}</h2>{d}</div>"


def img_topo():
    return pagina(f"""
<div class="card" style="padding:30px;background:radial-gradient(120% 140% at 0% 0%,#1a3bc7 0%,#12205e 45%,#0b1020 100%);border-color:#2a3a7a;display:flex;gap:30px;align-items:center">
 <div class="grade"></div>
 <div style="flex:1;position:relative">
  <img src="{uri(R / 'assets' / 'medalha.png')}" style="width:84px;height:84px;display:block">
  <div class="mono" style="color:var(--yel);font-size:16px;font-weight:600;margin-top:16px">// app de Android · web</div>
  <div style="font-size:52px;font-weight:800;line-height:1.02;margin:8px 0 12px;letter-spacing:-1.5px">Trilha diária</div>
  <div style="font-size:19px;font-weight:600;color:#d3dcff;line-height:1.4">Meu app de estudo para não largar a trilha full stack.</div>
  <div style="font-size:16px;color:#b8c2e6;margin-top:10px;line-height:1.55">Meta do dia, ofensiva, cards de reforço e alertas no celular. Eu estudo na Alura; o app acompanha e cobra.</div>
  <div style="margin-top:18px"><span class="chip"><i style="background:#3ddc84"></i>Android</span><span class="chip"><i style="background:var(--azul)"></i>Web</span><span class="chip"><i style="background:#3ecf8e"></i>Supabase</span></div>
 </div>
 <div style="position:relative;margin-right:10px">{cel('missoes', 250)}</div>
</div>""", ), 760


def img_sobre():
    nums = [('5', 'dias de estudo por semana, de segunda a sexta'), ('39', 'cursos no caminho, em 9 fases'), ('2', 'alertas por dia: no horário do lembrete e às 21h30')]
    blocos = ''.join(f"""<div style="flex:1;background:var(--pn);border:1.5px solid var(--lin);border-radius:14px;padding:16px 18px">
   <div style="font-size:40px;font-weight:800;color:var(--yel);line-height:1">{n}</div>
   <div style="font-size:16px;color:var(--mut);margin-top:6px;line-height:1.35">{E(t)}</div></div>""" for n, t in nums)
    return pagina(f"""<div class="card"><div class="grade"></div>{secao('01', 'O que é')}
 <div style="position:relative">
  <p style="margin:0 0 12px;font-size:17px;line-height:1.65;color:#d3d9f0">Um app no estilo de jogo para estudar um pouco todo dia. Ele calcula quanto estudar em cada dia para entregar o curso da semana no prazo e diz se estou <b>em dia, adiantado ou atrasado</b>.</p>
  <p style="margin:0 0 18px;font-size:17px;line-height:1.65;color:#d3d9f0">O progresso fica salvo na minha conta e aparece igual no celular e no computador.</p>
  <div style="display:flex;gap:12px">{blocos}</div>
 </div></div>"""), 600


def img_telas(n, titulo, telas, direita=''):
    cols = ''.join(f"<div style='flex:1;display:flex;flex-direction:column;align-items:center'>{cel(nome, 228)}<div class='leg'>{E(t)}<small>{E(s)}</small></div></div>" for nome, t, s in telas)
    cab = secao(n, titulo, direita) if n else ''
    return pagina(f"""<div class="card" style="padding:26px 24px 28px"><div class="grade"></div>{cab}
 <div style="display:flex;gap:18px;position:relative;padding:4px 8px 0">{cols}</div></div>"""), 900


def img_como():
    passos = [('Estudo na Alura', 'O app não substitui a aula: ele acompanha. No curso da semana eu marco o progresso em %.'),
              ('Bato a meta do dia', 'Somo os minutos estudados e faço as tarefas: explicar um termo em voz alta, anotar o que aprendi, revisar cards.'),
              ('Reviso com cards', 'Cada curso tem 5 termos. Eu explico, viro o card e dou a nota: difícil volta amanhã, fácil só daqui a uma semana.'),
              ('Recebo os alertas', 'No horário do lembrete, e de novo às 21h30 se a meta não foi batida. Bateu a meta, o segundo alerta some.'),
              ('Levo para o chat', 'As minhas explicações viram um texto pronto para colar no Claude e receber correção.')]
    lin = ''.join(f"""<div style="display:flex;gap:16px;align-items:flex-start;padding:14px 0;{'border-top:1.5px solid var(--lin)' if i else ''}">
  <div style="width:38px;height:38px;border-radius:50%;background:var(--yel);color:#15161c;display:flex;align-items:center;justify-content:center;font:700 17px 'JetBrains Mono';flex:none">{i + 1}</div>
  <div><div style="font-size:19px;font-weight:700">{E(t)}</div><div style="font-size:16px;color:#c3cced;line-height:1.5;margin-top:2px">{E(d)}</div></div></div>""" for i, (t, d) in enumerate(passos))
    return pagina(f"""<div class="card"><div class="grade"></div>{secao('03', 'Como funciona')}<div style="position:relative">{lin}</div></div>"""), 800


def img_instalar():
    passos = ['No celular, abra a página de versões e baixe o arquivo trilha-diaria.apk.',
              'Toque no arquivo. Se o Android pedir, permita instalar apps desta fonte.',
              'Entre com a sua conta e permita as notificações.']
    lin = ''.join(f"<div style='display:flex;gap:12px;margin:0 0 12px'><span class='mono' style='color:var(--yel);font-weight:700'>{i + 1}.</span><span style='font-size:17px;line-height:1.5;color:#d3d9f0'>{E(p)}</span></div>" for i, p in enumerate(passos))
    return pagina(f"""<div class="card" style="background:radial-gradient(100% 160% at 100% 0%,#18307f 0%,#0b1020 70%)"><div class="grade"></div>{secao('04', 'Instalar no Android')}
 <div style="display:flex;gap:26px;align-items:center;position:relative">
  <div style="flex:1">{lin}<div style="font-size:16px;color:var(--mut);line-height:1.5">Versão nova instala por cima da antiga, sem perder o login.</div></div>
  <div style="flex:none;text-align:center">
   <div style="background:var(--yel);color:#15161c;border-radius:14px;padding:16px 26px;font-size:20px;font-weight:800;box-shadow:6px 6px 0 var(--cob)">Baixar o APK ↓</div>
   <div class="mono" style="color:var(--mut);margin-top:12px">Android 7 ou mais novo</div></div>
 </div></div>"""), 500


def img_dentro():
    chips = [('HTML, CSS e JavaScript', '#f7df1e'), ('Capacitor', '#53b9ff'), ('Notificações locais', '#ffd23f'), ('Supabase', '#3ecf8e'),
             ('PostgreSQL', '#4169e1'), ('Row Level Security', '#e8ecf8'), ('GitHub Actions', '#4d7cff'), ('GitHub Pages', '#9aa4c7')]
    ch = ''.join(f"<span class='chip'><i style='background:{c}'></i>{E(t)}</span>" for t, c in chips)
    itens = [('Uma tabela só', 'Cada linha tem dono: o banco só entrega e só aceita as linhas de quem está logado.'),
             ('Uma conta só', 'Cadastro fechado no painel e travado no banco. A chave do app é a pública, que sozinha não lê nada.'),
             ('APK automático', 'A cada mudança, o GitHub monta o APK e publica na página de versões.')]
    blocos = ''.join(f"""<div style="flex:1;background:var(--pn);border:1.5px solid var(--lin);border-radius:14px;padding:16px 18px">
  <div style="font-size:18px;font-weight:700">{E(t)}</div><div style="font-size:16px;color:#c3cced;line-height:1.5;margin-top:4px">{E(d)}</div></div>""" for t, d in itens)
    return pagina(f"""<div class="card"><div class="grade"></div>{secao('05', 'Por dentro')}
 <div style="position:relative"><div>{ch}</div><div style="display:flex;gap:12px;margin-top:10px">{blocos}</div></div></div>"""), 600


def img_assina():
    return pagina(f"""<div class="card" style="text-align:center;padding:28px;background:radial-gradient(100% 160% at 50% 0%,#18307f 0%,#0b1020 70%)"><div class="grade"></div>
 <div class="mono" style="color:var(--yel);font-size:16px;font-weight:600;position:relative">// projeto pessoal</div>
 <div style="font-size:40px;font-weight:800;letter-spacing:-1px;margin-top:6px;position:relative">feito por Lucas Silva</div>
 <div style="font-size:17px;color:#c3cced;margin-top:6px;position:relative">Front-end pleno estudando para virar full stack. Este app é parte do caminho.</div>
</div>"""), 400


def todas():
    t1 = [('missoes', 'Hoje', 'meta do dia e tarefas'), ('caminho', 'Caminho', 'os cursos em gemas'), ('ofensiva', 'Ofensiva', 'dias seguidos')]
    t2 = [('cards', 'Cards', 'explique sem olhar'), ('cards-verso', 'Nota', 'difícil, médio ou fácil'), ('perfil', 'Perfil', 'situação e medalhas')]
    return [('topo.png', *img_topo()), ('sobre.png', *img_sobre()),
            ('telas-1.png', *img_telas('02', 'As telas', t1, 'dados de exemplo')), ('telas-2.png', *img_telas('', '', t2)),
            ('como.png', *img_como()), ('instalar.png', *img_instalar()), ('dentro.png', *img_dentro()), ('assinatura.png', *img_assina())]


def render(rel, doc, altura):
    destino = OUT / rel
    with tempfile.TemporaryDirectory() as tmp:
        h = pathlib.Path(tmp) / 'p.html'
        h.write_text(doc, encoding='utf-8')
        subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--default-background-color=00000000', '--allow-file-access-from-files',
                        f'--user-data-dir={tmp}/u', '--force-device-scale-factor=3', '--virtual-time-budget=6000',
                        f'--window-size=900,{altura}', f'--screenshot={destino}', h.as_uri()], check=True, capture_output=True)
    im = Image.open(destino).convert('RGBA')
    caixa = im.getchannel('A').getbbox()
    if caixa:
        im = im.crop(caixa)
    im.save(destino, optimize=True)
    return rel


if __name__ == '__main__':
    filtro = sys.argv[1] if len(sys.argv) > 1 else ''
    lista = [x for x in todas() if filtro in x[0]]
    with ThreadPoolExecutor(4) as ex:
        for rel in ex.map(lambda x: render(*x), lista):
            print('ok', rel)
