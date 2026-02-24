# 🚀 Guia Rápido de Configuração

## ✅ Passo 1: Dependências Instaladas

As dependências Python já foram instaladas com sucesso:
- ✅ google-api-python-client
- ✅ google-auth-httplib2
- ✅ google-auth-oauthlib

---

## 📋 Passo 2: Configurar Credenciais do Google Cloud

### 2.1 Acessar Google Cloud Console

1. Acesse: https://console.cloud.google.com/
2. Faça login com sua conta Google (a mesma do Gmail que deseja organizar)

### 2.2 Criar um Novo Projeto

1. No topo da página, clique no seletor de projetos
2. Clique em **"NOVO PROJETO"**
3. Nome do projeto: `Gmail Organizer` (ou outro nome de sua preferência)
4. Clique em **"CRIAR"**
5. Aguarde a criação e selecione o projeto criado

### 2.3 Ativar a Gmail API

1. No menu lateral (☰), vá em: **"APIs e Serviços"** → **"Biblioteca"**
2. Na barra de pesquisa, digite: **"Gmail API"**
3. Clique em **"Gmail API"** nos resultados
4. Clique no botão **"ATIVAR"**
5. Aguarde a ativação (pode levar alguns segundos)

### 2.4 Configurar Tela de Consentimento OAuth

1. No menu lateral, vá em: **"APIs e Serviços"** → **"Tela de consentimento OAuth"**
2. Selecione **"Externo"** (se for conta pessoal)
3. Clique em **"CRIAR"**
4. Preencha os campos obrigatórios:
   - **Nome do app**: Gmail Organizer
   - **E-mail de suporte do usuário**: seu e-mail
   - **E-mail do desenvolvedor**: seu e-mail
5. Clique em **"SALVAR E CONTINUAR"**
6. Em **"Escopos"**: clique em **"SALVAR E CONTINUAR"** (não precisa adicionar nada)
7. Em **"Usuários de teste"**:
   - Clique em **"+ ADD USERS"**
   - Adicione seu e-mail do Gmail
   - Clique em **"ADICIONAR"**
8. Clique em **"SALVAR E CONTINUAR"**
9. Revise e clique em **"VOLTAR PARA O PAINEL"**

### 2.5 Criar Credenciais OAuth 2.0

1. No menu lateral, vá em: **"APIs e Serviços"** → **"Credenciais"**
2. Clique em **"+ CRIAR CREDENCIAIS"** (topo da página)
3. Selecione **"ID do cliente OAuth"**
4. Tipo de aplicativo: **"Aplicativo para computador"**
5. Nome: **"Gmail Organizer Desktop"**
6. Clique em **"CRIAR"**
7. Uma janela aparecerá com suas credenciais - clique em **"FAZER DOWNLOAD DO JSON"**
8. **IMPORTANTE**: Renomeie o arquivo baixado para: `credentials.json`
9. **IMPORTANTE**: Mova o arquivo `credentials.json` para a pasta do projeto:
   ```
   C:\Users\gladson\Desktop\automação gmail\
   ```

---

## 🎯 Passo 3: Executar o Sistema

### 3.1 Verificar se credentials.json está na pasta

Certifique-se de que o arquivo `credentials.json` está na pasta do projeto.

### 3.2 Executar pela primeira vez

Abra o PowerShell nesta pasta e execute:

```powershell
python main.py
```

### 3.3 Autorizar o aplicativo

1. Uma janela do navegador abrirá automaticamente
2. Faça login com sua conta Google
3. Você verá um aviso: **"Google hasn't verified this app"**
   - Clique em **"Advanced"** (Avançado)
   - Clique em **"Go to Gmail Organizer (unsafe)"** (pode variar o texto)
4. Revise as permissões solicitadas
5. Clique em **"Allow"** (Permitir)
6. Você verá: "The authentication flow has completed"
7. Pode fechar a aba do navegador
8. Volte para o terminal - o sistema começará a processar seus e-mails!

### 3.4 Próximas execuções

Nas próximas vezes, basta executar:

```powershell
python main.py
```

O sistema não pedirá login novamente (usará o token salvo).

---

## 🔍 Verificação Rápida

Antes de executar, certifique-se:

- ✅ Python instalado (versão 3.7+)
- ✅ Dependências instaladas (`pip install -r requirements.txt`)
- ✅ Arquivo `credentials.json` na pasta do projeto
- ✅ Gmail API ativada no Google Cloud Console
- ✅ Seu e-mail adicionado como usuário de teste

---

## 🆘 Problemas Comuns

### "credentials.json não encontrado"
- Verifique se o arquivo está na pasta correta
- Verifique se o nome está exatamente como `credentials.json`

### "Access blocked: This app's request is invalid"
- Volte ao Google Cloud Console
- Verifique se adicionou seu e-mail nos "Usuários de teste"

### Erro de autenticação
- Delete o arquivo `token.pickle` (se existir)
- Execute novamente `python main.py`

### E-mails não sendo categorizados
- Verifique se as palavras-chave em `classifier.py` correspondem aos seus e-mails
- Adicione mais palavras-chave relevantes

---

## 📞 Próximos Passos

Após a primeira execução bem-sucedida:

1. Verifique seu Gmail - os e-mails devem estar organizados nos marcadores
2. Ajuste as palavras-chave em `classifier.py` se necessário
3. Configure execução automática (agendador do Windows) se desejar

---

**💡 Dica**: Na primeira execução, teste com `max_emails=10` para ver como funciona antes de processar muitos e-mails.

Edite em `main.py` linha 143:
```python
stats = process_emails(gmail_service, classifier, label_ids, max_emails=10)
```
