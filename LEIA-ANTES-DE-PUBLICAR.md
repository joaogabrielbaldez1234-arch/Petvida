# Amora Pet 2.0 — checklist de publicação e apresentação

## Situação do pacote
- Site estático em HTML, CSS e JavaScript.
- Estrutura compatível com GitHub Pages: páginas e recursos usam caminhos relativos.
- Verificação local concluída: 18 páginas HTML, referências locais (exceto duas fotos opcionais) e sintaxe dos arquivos JavaScript/Python sem erros.
- A conexão com o projeto Supabase está configurada no `assets/js/config.js` com URL e chave pública. A chave pública pode ficar no navegador; nunca coloque uma chave `service_role` no site.

## Antes de publicar
1. No Supabase, abra **SQL Editor** e execute todo o arquivo `supabase/01_migracao_amora_pet_2_0.sql`.
2. Depois de criar uma conta de teste no site, promova essa conta a administradora executando no SQL Editor o comando indicado no `README.md`, substituindo pelo e-mail correto.
3. Em **Authentication → URL Configuration**, configure **Site URL** e **Redirect URLs** com o endereço final do GitHub Pages.
4. Confira os dados reais da clínica no `tools/build.py` antes de regenerar o site. No pacote atual, endereço, consulta do mapa e e-mail estão vazios; a página deve ser apresentada como projeto demonstrativo até esses dados serem definidos.
5. O WhatsApp configurado no pacote deve ser confirmado pelo responsável antes de divulgar.

## Publicação no GitHub Pages
Envie o conteúdo desta pasta para a raiz do repositório que hospedará o site (incluindo `index.html`, `assets/`, `supabase/` e `.nojekyll`). Em **Settings → Pages**, selecione a branch `main` e a pasta `/ (root)`.

## Teste rápido para a apresentação
- Abrir a página inicial e navegar pelas páginas principais.
- Criar uma conta de teste e entrar/sair.
- Cadastrar um animal.
- Fazer um agendamento de teste e conferir se aparece na conta.
- Entrar com a conta administradora e conferir o painel.
- Testar os links de WhatsApp e localização.
- Não usar dados pessoais reais de clientes ou animais durante a demonstração.

## Observações
- `assets/img/hero.jpg` e `assets/img/clinica.jpg` são imagens opcionais; não estão incluídas neste ZIP. O site mantém a apresentação sem elas.
- A checagem dos arquivos não comprova que o banco Supabase já recebeu a migração nem que cadastro/agendamento funcionam no ambiente online. Esses passos precisam ser testados após a publicação.
