"""
Classificador de e-mails baseado em regras de assunto e remetente
"""


class EmailClassifier:
    """Classe responsável por classificar e-mails em categorias"""
    
    def __init__(self):
        """Inicializa o classificador com as regras de classificação"""
        self.rules = {
            'cobranças': {
                'keywords': [
                    'boleto', 'fatura', 'pagamento', 'cobrança', 'vencimento',
                    'débito', 'mensalidade', 'parcela', 'nota fiscal', 'duplicata',
                    'valor a pagar', 'valor devido'
                ]
            },
            'importantes': {
                'keywords': [
                    'urgente', 'importante', 'atenção', 'prioridade', 'imediato',
                    'crítico', 'emergência', 'necessário', 'obrigatório'
                ]
            },
            'vagas com minha cara': {
                'keywords': [
                    'processo seletivo', 'entrevista', 'recrutador', 'vaga',
                    'oportunidade', 'candidatura', 'seleção', 'recrutamento',
                    'cargo', 'posição', 'linkedin', 'curriculo', 'cv',
                    'developer', 'desenvolvedor', 'programador', 'tech'
                ]
            },
            'Aprovação de vagas': {
                'keywords': [
                    'aprovado', 'parabéns', 'selecionado', 'aceito', 'bem-vindo',
                    'contratado', 'próxima fase', 'próxima etapa', 'avançou',
                    'sucesso na candidatura', 'feliz em informar'
                ]
            }
        }
    
    def classify(self, subject, from_email):
        """
        Classifica um e-mail com base no assunto e remetente
        
        Args:
            subject (str): Assunto do e-mail
            from_email (str): Remetente do e-mail
            
        Returns:
            list: Lista de categorias que se aplicam ao e-mail
        """
        if not subject:
            subject = ""
        if not from_email:
            from_email = ""
        
        # Converte para minúsculas para comparação case-insensitive
        text_to_analyze = f"{subject} {from_email}".lower()
        
        matched_categories = []
        
        # Verifica cada regra
        for category, rules in self.rules.items():
            keywords = rules['keywords']
            
            # Verifica se alguma palavra-chave está presente
            for keyword in keywords:
                if keyword.lower() in text_to_analyze:
                    matched_categories.append(category)
                    break  # Não precisa verificar outras keywords desta categoria
        
        return matched_categories
    
    def get_all_categories(self):
        """
        Retorna todas as categorias disponíveis
        
        Returns:
            list: Lista com nomes de todas as categorias
        """
        return list(self.rules.keys())
    
    def add_keyword(self, category, keyword):
        """
        Adiciona uma nova palavra-chave a uma categoria
        
        Args:
            category (str): Nome da categoria
            keyword (str): Palavra-chave a ser adicionada
            
        Returns:
            bool: True se adicionado com sucesso, False caso contrário
        """
        if category in self.rules:
            if keyword.lower() not in [k.lower() for k in self.rules[category]['keywords']]:
                self.rules[category]['keywords'].append(keyword)
                return True
        return False
    
    def remove_keyword(self, category, keyword):
        """
        Remove uma palavra-chave de uma categoria
        
        Args:
            category (str): Nome da categoria
            keyword (str): Palavra-chave a ser removida
            
        Returns:
            bool: True se removido com sucesso, False caso contrário
        """
        if category in self.rules:
            try:
                # Remove case-insensitive
                self.rules[category]['keywords'] = [
                    k for k in self.rules[category]['keywords'] 
                    if k.lower() != keyword.lower()
                ]
                return True
            except ValueError:
                return False
        return False
    
    def get_category_keywords(self, category):
        """
        Obtém todas as palavras-chave de uma categoria
        
        Args:
            category (str): Nome da categoria
            
        Returns:
            list: Lista de palavras-chave ou None se categoria não existe
        """
        if category in self.rules:
            return self.rules[category]['keywords']
        return None
