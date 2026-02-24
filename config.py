"""
Arquivo de configuração do sistema de organização de e-mails
"""

# Configurações da API do Gmail
SCOPES = ['https://www.googleapis.com/auth/gmail.modify']
CREDENTIALS_FILE = 'credentials.json'
TOKEN_FILE = 'token.pickle'

# Configurações de processamento
MAX_EMAILS_PER_RUN = 50  # Número máximo de e-mails a processar por execução
BATCH_SIZE = 10  # Tamanho do lote para processamento em batch (futuro)

# Configurações de labels (marcadores)
DEFAULT_LABELS = [
    'cobranças',
    'importantes',
    'vagas com minha cara',
    'Aprovação de vagas'
]

# Configurações de logging
LOG_LEVEL = 'INFO'  # DEBUG, INFO, WARNING, ERROR, CRITICAL
LOG_FILE = 'gmail_organizer.log'

# Configurações de retry
MAX_RETRIES = 3  # Número máximo de tentativas em caso de erro
RETRY_DELAY = 2  # Delay entre tentativas (em segundos)
