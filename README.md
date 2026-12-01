# Amora Pet 2.0

Site estático (HTML/CSS/JS puro) + Supabase. Compatível com GitHub Pages (todos os caminhos são relativos).

## 1. Banco de dados (Supabase) — fazer UMA vez
1. Supabase → **SQL Editor** → cole `supabase/01_migracao_amora_pet_2_0.sql` → **Run**.
   - Só cria objetos novos `amora_*`. Não altera `create_booking`, usuários nem tabelas do PetVida.
   - Desfazer: `supabase/02_rollback_amora_pet_2_0.sql` (apaga só os dados `amora_*`).
2. Torne-se administrador (troque o e-mail, após criar sua conta no site):
   `update public.amora_profiles set role='admin' where id=(select id from auth.users where email='SEU-EMAIL');`
3. Supabase → **Authentication → URL Configuration**: em *Site URL* e *Redirect URLs* coloque o endereço do site
   (ex.: `https://SEU-USUARIO.github.io/SEU-REPO/`) — necessário para confirmar e-mail e recuperar senha.
4. (Opcional) Authentication → Providers → Email: desative "Confirm email" se quiser cadastro sem confirmação.

## 2. Dados da clínica
Edite `SITE` em `tools/build.py` (endereço, maps_query, e-mail, horários) e rode `python3 tools/build.py`.
Fotos reais (opcional): coloque `assets/img/hero.jpg` e `assets/img/clinica.jpg` — aparecem sozinhas sobre a ilustração.

## 3. Publicar no GitHub Pages
Envie TODO o conteúdo desta pasta para a raiz do repositório atual (substituindo o `index.html` do PetVida) →
Settings → Pages → Branch `main` / pasta `/ (root)`. O endereço do site não muda.

## Segurança
Somente a chave pública (publishable) está no front-end. A `service_role` nunca é usada. Todo acesso é protegido por RLS.


## 4. Correção de robustez (pacote auditado)
- O conteúdo com classe `reveal` permanece visível mesmo se JavaScript, CDN ou `IntersectionObserver` não carregar.
- A estrutura original `assets/css`, `assets/js`, `assets/img` e `supabase` foi preservada; envie o conteúdo do ZIP para a raiz do repositório.
- Imagens `hero.jpg` e `clinica.jpg` são opcionais; sem elas, a ilustração vetorial e os estilos continuam funcionando.
- O pacote não inclui credenciais administrativas. A chave Supabase no `assets/js/config.js` é uma chave pública e as permissões reais dependem das políticas RLS no banco.
- Antes de usar cadastro/agendamento em produção, execute a migração SQL e valide as políticas no Supabase. O pacote foi auditado estaticamente; não é possível confirmar o estado remoto do banco nem realizar login/agendamento sem acesso de teste autorizado.
