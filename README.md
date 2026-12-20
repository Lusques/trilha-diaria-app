# Trilha diária

App de estudo com o Alexander, o pato do Estúdio Lanternim. Acompanha a trilha full stack da Alura: missões do dia, ofensiva, cards de reforço e o caminho dos cursos.

- **Site:** publicado pelo GitHub Pages a partir da pasta `www/`.
- **Conta e sincronização:** Supabase, com login por e-mail e senha. Cada pessoa só lê e grava as próprias linhas (row level security), e cadastros novos estão fechados.
- **Android:** em breve, com Capacitor e alertas às 19:00 e às 21:30.

## Montar

```
npm install
npm run build
```

O `build` junta `src/modelo.html`, os dados dos cursos e o Alexander em `www/index.html`.

## Sobre a chave em `www/config.js`

É a chave **pública** do Supabase, feita para ficar no app. Sem login ela não lê nem grava nada. A chave secreta nunca entra no repositório.

---

um app Lanternim
