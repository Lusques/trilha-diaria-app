-- Esquema do banco da Trilha diária (Supabase). Já aplicado no projeto; fica aqui como registro.

-- 1. Tabela única: cada pessoa vê e muda só as próprias linhas
create table if not exists public.registros (
  user_id uuid not null default auth.uid() references auth.users(id) on delete cascade,
  colecao text not null check (colecao in ('dias','cursos','cfg','cards')),
  chave text not null,
  valor jsonb not null,
  atualizado timestamptz not null default now(),
  primary key (user_id, colecao, chave)
);
alter table public.registros enable row level security;
create policy "ler os meus" on public.registros for select to authenticated using ((select auth.uid()) = user_id);
create policy "criar os meus" on public.registros for insert to authenticated with check ((select auth.uid()) = user_id);
create policy "mudar os meus" on public.registros for update to authenticated using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);
create policy "apagar os meus" on public.registros for delete to authenticated using ((select auth.uid()) = user_id);
revoke all on public.registros from anon;
grant select, insert, update, delete on public.registros to authenticated;

-- 2. Cadastro fechado: além de "Allow new users to sign up" desligado no painel,
--    este gatilho recusa qualquer conta nova, venha de onde vier.
create schema if not exists privado;
revoke all on schema privado from public, anon, authenticated;
create or replace function privado.bloquear_cadastro() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  raise exception 'Este app nao aceita novos cadastros';
end;
$$;
revoke all on function privado.bloquear_cadastro() from public, anon, authenticated;
drop trigger if exists bloquear_cadastro on auth.users;
create trigger bloquear_cadastro before insert on auth.users
for each row execute function privado.bloquear_cadastro();
