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


## Pacote de publicação simplificado
Este ZIP foi preparado para o fluxo de upload pelo celular: os HTML, CSS, JavaScript e SVG ficam todos na raiz do repositório.
Os caminhos internos das páginas foram ajustados para essa estrutura plana. Não misture este pacote com uma cópia antiga em subpastas `assets/`.
O conteúdo com animação `reveal` fica visível mesmo se o JavaScript não iniciar.
A página de serviços inclui cartões estáticos de reserva para continuar utilizável se o carregamento dinâmico do Supabase falhar.
A conexão com o Supabase ainda exige teste no projeto real e políticas RLS adequadas; não foi possível validar operações remotas nesta auditoria local.
