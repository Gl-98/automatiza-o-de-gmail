"""
Serviço de conexão e interação com a API do Gmail usando OAuth 2.0
"""

import os.path
import pickle
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# Escopos necessários para ler, modificar e gerenciar labels
SCOPES = ['https://www.googleapis.com/auth/gmail.modify']


class GmailService:
    """Classe para gerenciar a conexão e operações com a API do Gmail"""
    
    def __init__(self):
        """Inicializa o serviço do Gmail"""
        self.service = None
        self.creds = None
        
    def authenticate(self):
        """
        Autentica o usuário usando OAuth 2.0
        
        Returns:
            bool: True se autenticação foi bem-sucedida, False caso contrário
        """
        try:
            # Verifica se já existe um token salvo
            if os.path.exists('token.pickle'):
                with open('token.pickle', 'rb') as token:
                    self.creds = pickle.load(token)
            
            # Se não há credenciais válidas disponíveis, solicita login
            if not self.creds or not self.creds.valid:
                if self.creds and self.creds.expired and self.creds.refresh_token:
                    print("Renovando token de autenticação...")
                    self.creds.refresh(Request())
                else:
                    if not os.path.exists('credentials.json'):
                        raise FileNotFoundError(
                            "Arquivo 'credentials.json' não encontrado. "
                            "Por favor, baixe suas credenciais do Google Cloud Console."
                        )
                    
                    print("Iniciando processo de autenticação...")
                    flow = InstalledAppFlow.from_client_secrets_file(
                        'credentials.json', SCOPES
                    )
                    self.creds = flow.run_local_server(port=0)
                
                # Salva as credenciais para a próxima execução
                with open('token.pickle', 'wb') as token:
                    pickle.dump(self.creds, token)
                    print("Token salvo com sucesso!")
            
            # Constrói o serviço da API do Gmail
            self.service = build('gmail', 'v1', credentials=self.creds)
            print("Autenticação realizada com sucesso!")
            return True
            
        except FileNotFoundError as e:
            print(f"Erro: {e}")
            return False
        except Exception as e:
            print(f"Erro durante autenticação: {e}")
            return False
    
    def get_labels(self):
        """
        Obtém todos os labels (marcadores) da conta
        
        Returns:
            list: Lista de labels ou None se houver erro
        """
        try:
            results = self.service.users().labels().list(userId='me').execute()
            labels = results.get('labels', [])
            return labels
        except HttpError as error:
            print(f"Erro ao obter labels: {error}")
            return None
    
    def create_label(self, label_name):
        """
        Cria um novo label (marcador) se ele não existir
        
        Args:
            label_name (str): Nome do label a ser criado
            
        Returns:
            str: ID do label criado ou existente
        """
        try:
            # Verifica se o label já existe
            labels = self.get_labels()
            if labels:
                for label in labels:
                    if label['name'].lower() == label_name.lower():
                        print(f"Label '{label_name}' já existe.")
                        return label['id']
            
            # Cria o novo label
            label_object = {
                'name': label_name,
                'labelListVisibility': 'labelShow',
                'messageListVisibility': 'show'
            }
            
            created_label = self.service.users().labels().create(
                userId='me',
                body=label_object
            ).execute()
            
            print(f"Label '{label_name}' criado com sucesso!")
            return created_label['id']
            
        except HttpError as error:
            print(f"Erro ao criar label '{label_name}': {error}")
            return None
    
    def get_messages(self, max_results=100, query='in:inbox'):
        """
        Obtém mensagens da caixa de entrada
        
        Args:
            max_results (int): Número máximo de mensagens a retornar
            query (str): Query de pesquisa (padrão: mensagens na inbox)
            
        Returns:
            list: Lista de mensagens ou lista vazia se houver erro
        """
        try:
            results = self.service.users().messages().list(
                userId='me',
                maxResults=max_results,
                q=query
            ).execute()
            
            messages = results.get('messages', [])
            print(f"Encontradas {len(messages)} mensagens.")
            return messages
            
        except HttpError as error:
            print(f"Erro ao obter mensagens: {error}")
            return []
    
    def get_message_details(self, msg_id):
        """
        Obtém detalhes completos de uma mensagem
        
        Args:
            msg_id (str): ID da mensagem
            
        Returns:
            dict: Detalhes da mensagem ou None se houver erro
        """
        try:
            message = self.service.users().messages().get(
                userId='me',
                id=msg_id,
                format='full'
            ).execute()
            return message
            
        except HttpError as error:
            print(f"Erro ao obter detalhes da mensagem {msg_id}: {error}")
            return None
    
    def modify_message(self, msg_id, add_label_ids=None, remove_label_ids=None):
        """
        Modifica os labels de uma mensagem
        
        Args:
            msg_id (str): ID da mensagem
            add_label_ids (list): Lista de IDs de labels para adicionar
            remove_label_ids (list): Lista de IDs de labels para remover
            
        Returns:
            bool: True se modificação foi bem-sucedida, False caso contrário
        """
        try:
            body = {}
            if add_label_ids:
                body['addLabelIds'] = add_label_ids
            if remove_label_ids:
                body['removeLabelIds'] = remove_label_ids
            
            self.service.users().messages().modify(
                userId='me',
                id=msg_id,
                body=body
            ).execute()
            
            return True
            
        except HttpError as error:
            print(f"Erro ao modificar mensagem {msg_id}: {error}")
            return False
    
    def get_label_id_by_name(self, label_name):
        """
        Obtém o ID de um label pelo nome
        
        Args:
            label_name (str): Nome do label
            
        Returns:
            str: ID do label ou None se não encontrado
        """
        labels = self.get_labels()
        if labels:
            for label in labels:
                if label['name'].lower() == label_name.lower():
                    return label['id']
        return None
    
    def extract_subject_and_from(self, message):
        """
        Extrai o assunto e remetente de uma mensagem
        
        Args:
            message (dict): Objeto da mensagem
            
        Returns:
            tuple: (subject, from) ou (None, None) se não encontrado
        """
        try:
            headers = message['payload']['headers']
            subject = None
            from_email = None
            
            for header in headers:
                if header['name'].lower() == 'subject':
                    subject = header['value']
                elif header['name'].lower() == 'from':
                    from_email = header['value']
            
            return subject, from_email
            
        except (KeyError, TypeError) as error:
            print(f"Erro ao extrair informações da mensagem: {error}")
            return None, None
