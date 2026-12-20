# Trilha diária

App de estudo com o Alexander, o pato do Estúdio Lanternim. Acompanha a trilha full stack da Alura: missões do dia, ofensiva, cards de reforço e o caminho dos cursos.

- **Site:** publicado pelo GitHub Pages a partir da pasta `www/`.
- **Conta e sincronização:** Supabase, com login por e-mail e senha. Cada pessoa só lê e grava as próprias linhas (row level security), e cadastros novos estão fechados.
- **Android:** app com Capacitor e alertas no horário do lembrete e às 21:30 nos dias de estudo (o das 21:30 some quando a meta do dia é batida). O GitHub Actions monta o APK a cada mudança e publica em [Versões](https://github.com/Lusques/trilha-diaria-app/releases/latest).

## Instalar no Android

1. No celular, abra a [última versão](https://github.com/Lusques/trilha-diaria-app/releases/latest) e baixe `trilha-diaria.apk`.
2. Toque no arquivo. Se o Android pedir, permita instalar apps desta fonte.
3. Entre com a sua conta e permita as notificações.

Versões novas instalam por cima da antiga: o APK sai sempre com a mesma chave de teste (`android/app/trilha-debug.keystore`, senha padrão `android`, que não é segredo).

## Montar

```
npm install
npm run build      # só o site
npm run android    # site + projeto Android
```

O `build` junta `src/modelo.html`, os dados dos cursos e o Alexander em `www/index.html`.

## Sobre a chave em `www/config.js`

É a chave **pública** do Supabase, feita para ficar no app. Sem login ela não lê nem grava nada. A chave secreta nunca entra no repositório.

---

um app Lanternim
