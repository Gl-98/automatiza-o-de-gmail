# 📧 Sistema de Organização Automática de E-mails do Gmail

Sistema inteligente em Python que organiza automaticamente seus e-mails do Gmail usando a API oficial do Google. O sistema classifica e-mails com base em regras personalizáveis e os move para marcadores específicos.

## 🚀 Funcionalidades

- ✅ **Autenticação segura** via OAuth 2.0 (sem senhas no código)
- ✅ **Classificação automática** baseada em assunto e remetente
- ✅ **Criação automática de marcadores** (labels)
- ✅ **Organização inteligente** com as seguintes categorias:
  - 💰 **cobranças**: boletos, faturas, pagamentos
  - ⚠️ **importantes**: e-mails urgentes e prioritários
  - 💼 **vagas com minha cara**: processos seletivos, entrevistas
  - 🎉 **Aprovação de vagas**: confirmações e aprovações
- ✅ **Remoção automática da inbox** após categorização
- ✅ **Tratamento robusto de erros**
- ✅ **Código limpo e profissional**

## 📋 Pré-requisitos

- Python 3.7 ou superior
- Conta do Google (Gmail)
- Acesso ao Google Cloud Console

## 🔧 Configuração

### 1. Configurar Credenciais no Google Cloud

1. Acesse o [Google Cloud Console](https://console.cloud.google.com/)
2. Crie um novo projeto ou selecione um existente
3. Ative a **Gmail API**:
   - No menu lateral, vá em "APIs e Serviços" → "Biblioteca"
   - Pesquise por "Gmail API"
   - Clique em "Ativar"
4. Crie credenciais OAuth 2.0:
   - Vá em "APIs e Serviços" → "Credenciais"
   - Clique em "Criar Credenciais" → "ID do cliente OAuth"
   - Tipo de aplicativo: "Aplicativo para computador"
   - Dê um nome (ex: "Gmail Organizer")
   - Clique em "Criar"
5. Baixe o arquivo JSON das credenciais
6. Renomeie o arquivo para `credentials.json`
7. Coloque o arquivo `credentials.json` na raiz do projeto

### 2. Instalar Dependências

```bash
# Criar ambiente virtual (recomendado)
python -m venv venv

# Ativar ambiente virtual
# No Windows:
venv\Scripts\activate
# No Linux/Mac:
source venv/bin/activate

# Instalar dependências
pip install -r requirements.txt
```

## 🎯 Como Usar

### Executar o Sistema

```bash
python main.py
```

### Primeira Execução

Na primeira vez que você executar:
1. Uma janela do navegador será aberta
2. Faça login com sua conta Google
3. Autorize o aplicativo a acessar seu Gmail
4. Um arquivo `token.pickle` será criado para futuras autenticações

### Execuções Subsequentes

O sistema usará o token salvo e não pedirá autenticação novamente, a menos que o token expire.

## 📁 Estrutura do Projeto

```
automação-gmail/
│
├── main.py                 # Script principal - orquestra todo o processo
├── gmail_service.py        # Serviço de conexão com Gmail API
├── classifier.py           # Lógica de classificação de e-mails
├── requirements.txt        # Dependências do projeto
├── README.md              # Documentação
├── .gitignore             # Arquivos a serem ignorados pelo Git
│
├── credentials.json       # Credenciais OAuth (não versionado)
└── token.pickle           # Token de autenticação (não versionado)
```

## 🔐 Segurança

- ✅ Nunca commite `credentials.json` ou `token.pickle`
- ✅ Esses arquivos estão no `.gitignore`
- ✅ Usa OAuth 2.0 (não armazena senhas)
- ✅ Token é armazenado localmente de forma segura

## 🎨 Personalização

### Adicionar Novas Regras de Classificação

Edite o arquivo `classifier.py` e adicione palavras-chave às categorias existentes ou crie novas categorias no dicionário `self.rules`.

Exemplo:
```python
'nova_categoria': {
    'keywords': ['palavra1', 'palavra2', 'palavra3']
}
```

### Modificar Número de E-mails Processados

No arquivo `main.py`, altere o parâmetro `max_emails`:

```python
stats = process_emails(gmail_service, classifier, label_ids, max_emails=100)
```

## 📊 Saída do Programa

O sistema exibe:
- Progresso da autenticação
- Criação/verificação de marcadores
- Processamento de cada e-mail
- Estatísticas finais:
  - Total de mensagens processadas
  - Mensagens categorizadas
  - Distribuição por categoria
  - Erros encontrados

## 🐛 Troubleshooting

### Erro: "credentials.json não encontrado"
- Certifique-se de ter baixado e renomeado o arquivo de credenciais corretamente

### Erro de autenticação
- Delete o arquivo `token.pickle` e execute novamente
- Verifique se a Gmail API está ativada no Google Cloud Console

### E-mails não sendo categorizados
- Verifique se as palavras-chave no `classifier.py` correspondem aos seus e-mails
- Adicione mais palavras-chave relevantes

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para:
- Reportar bugs
- Sugerir novas funcionalidades
- Enviar pull requests

## 📝 Licença

Este projeto é de código aberto e está disponível para uso livre.

## 👨‍💻 Autor

**Gladson**
- Projeto criado como portfólio profissional
- Demonstra habilidades em Python, APIs REST e automação

## 🌟 Próximas Melhorias

- [ ] Interface gráfica (GUI)
- [ ] Agendamento automático (cron/task scheduler)
- [ ] Machine Learning para classificação mais inteligente
- [ ] Suporte a múltiplas contas
- [ ] Dashboard com estatísticas
- [ ] Notificações de e-mails importantes

---

**⭐ Se este projeto foi útil, considere dar uma estrela no GitHub!**
