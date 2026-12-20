"""Tira prints das telas do app em tamanho de celular (390 x 844), com dados de exemplo.

Uso:  python ferramentas/prints.py
Saída: readme/prints/<tela>.png (3x). Não usa a sua conta: o banco é trocado por um falso.
"""
import json, pathlib, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image

R = pathlib.Path(__file__).resolve().parent.parent
SAIDA = R / 'readme' / 'prints'
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
ESCALA = 3

# dados de exemplo: quarta, 23/12/2026, terceiro dia da trilha
SEED = {
    'cfg': {'dias': [1, 2, 3, 4, 5], 'cap': 120, 'hora': '19:00'},
    'dias': {
        '2026-12-21': {'min': 100, 'meta': 100, 't': ['termo', 'diario', 'pct', 'cards'], 'rc': 5},
        '2026-12-22': {'min': 110, 'meta': 100, 't': ['termo', 'pct']},
        '2026-12-23': {'min': 45, 'meta': 100, 't': ['termo']},
    },
    'cards': {'1': {
        'requisição': {'cx': 2, 'prox': '2026-12-23', 'exp': 'É o pedido que o cliente manda ao servidor: método (GET, POST...), endereço, headers e às vezes um corpo.'},
        'resposta': {'cx': 1, 'prox': '2026-12-23', 'exp': 'O que o servidor devolve: um status code, headers e o corpo.'},
    }},
    'cursos': {'1': {'pct': 45, 'h': 8, 'nota': 'Status 4xx = erro do cliente, 5xx = erro do servidor.'}},
}
RELOGIO = "(()=>{const R=Date,off=new R(2026,11,23,16,30)-R.now();class D extends R{constructor(...a){super(...(a.length?a:[R.now()+off]))}static now(){return R.now()+off}};window.Date=D;localStorage.setItem('trilha-diaria-v2',%s)})()" % json.dumps(json.dumps(SEED, ensure_ascii=False))
# banco falso: já logado (ou não, na tela de entrada), sem tocar no Supabase
BANCO = """window.supabase={createClient:()=>{const q={select:async()=>({data:[],error:null}),upsert:async()=>({error:null})};
 const s=%s;return{from:()=>q,auth:{getSession:async()=>({data:{session:s}}),onAuthStateChange:(f)=>({data:{subscription:{unsubscribe(){}}}}),signInWithPassword:async()=>({error:null}),signOut:async()=>({})}}}};"""
LOGADO = "{user:{id:'exemplo',email:'voce@exemplo.com'}}"

TELAS = {  # nome: (rota, logado, ação depois de abrir)
    'entrada': ('#missoes', False, ''),
    'missoes': ('#missoes', True, ''),
    'caminho': ('#caminho', True, ''),
    'cards': ('#cards', True, ''),
    'cards-verso': ('#cards', True, "setTimeout(()=>document.getElementById('kVirar').click(),700)"),
    'ofensiva': ('#ofensiva', True, ''),
    'perfil': ('#perfil', True, ''),
    'curso': ('#curso-1', True, ''),
}


def tirar(nome, tmp):
    rota, logado, acao = TELAS[nome]
    pasta = tmp / nome
    (pasta / 'vendor').mkdir(parents=True)
    (pasta / 'vendor' / 'supabase.js').write_text(BANCO % (LOGADO if logado else 'null'), encoding='utf-8')
    shutil.copy(R / 'www' / 'config.js', pasta / 'config.js')
    h = (R / 'www' / 'index.html').read_text(encoding='utf-8')
    h = h.replace('<script src="vendor/supabase.js">', f'<script>{RELOGIO}</script>\n<script src="vendor/supabase.js">', 1)
    h = h.replace('</head>', '<style>.dica{display:none}</style></head>', 1)  # no celular não aparece a dica de teclado
    if acao:
        h = h.replace('</body>', f'<script>{acao}</script></body>')
    (pasta / 'p.html').write_text(h, encoding='utf-8')
    (pasta / 'w.html').write_text(f'<!DOCTYPE html><body style="margin:0;background:#000"><iframe src="p.html{rota}" style="width:390px;height:844px;border:0;display:block"></iframe></body>', encoding='utf-8')
    destino = SAIDA / f'{nome}.png'
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', f'--user-data-dir={pasta}/u', f'--force-device-scale-factor={ESCALA}',
                    '--allow-file-access-from-files', '--virtual-time-budget=9000', '--window-size=520,844', f'--screenshot={destino}', (pasta / 'w.html').as_uri()],
                   check=True, capture_output=True)
    Image.open(destino).crop((0, 0, 390 * ESCALA, 844 * ESCALA)).save(destino, optimize=True)
    return nome


if __name__ == '__main__':
    SAIDA.mkdir(parents=True, exist_ok=True)
    tmp = pathlib.Path(tempfile.mkdtemp())
    nomes = sys.argv[1:] or list(TELAS)
    with ThreadPoolExecutor(4) as ex:
        for n in ex.map(lambda n: tirar(n, tmp), nomes):
            print('ok', n)
