"""Monta www/index.html a partir de src/modelo.html (dados do curso e o Alexander)."""
import base64, io, shutil, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
h = (R / 'src/modelo.html').read_text(encoding='utf-8')
h = h.replace('__DADOS__', (R / 'src/dados.json').read_text(encoding='utf-8').strip())
for nome in ('aberto', 'piscando'):
    h = h.replace('__' + nome.upper() + '__', (R / f'src/alexander/{nome}.b64').read_text().strip())
(R / 'www/index.html').write_text(h, encoding='utf-8', newline='\n')
shutil.copy(R / 'node_modules/@supabase/supabase-js/dist/umd/supabase.js', R / 'www/vendor/supabase.js')
try:
    from PIL import Image, ImageDraw
    pato = Image.open(io.BytesIO(base64.b64decode((R / 'src/alexander/aberto.b64').read_text().strip()))).convert('RGBA')
    ic = Image.new('RGBA', (512, 512), (0, 0, 0, 0)); d = ImageDraw.Draw(ic)
    d.rounded_rectangle((0, 0, 511, 511), 112, fill='#14112b'); d.ellipse((56, 64, 456, 464), fill='#f0a63a')
    pato.thumbnail((380, 380)); ic.alpha_composite(pato, ((512 - pato.width) // 2, 272 - pato.height // 2))
    ic.save(R / 'www/icone.png')
except ImportError:
    print('sem Pillow: ícone não gerado')
print('www/index.html montado,', len(h), 'caracteres')
