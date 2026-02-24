"""
Sistema de Organização Automática de E-mails do Gmail
Autor: Gladson
Data: 2026
"""

import sys
from gmail_service import GmailService
from classifier import EmailClassifier


def setup_labels(gmail_service, classifier):
    """
    Configura todos os labels necessários
    
    Args:
        gmail_service (GmailService): Instância do serviço Gmail
        classifier (EmailClassifier): Instância do classificador
        
    Returns:
        dict: Dicionário mapeando nome da categoria para ID do label
    """
    print("\n" + "="*60)
    print("CONFIGURANDO LABELS (MARCADORES)")
    print("="*60)
    
    label_ids = {}
    categories = classifier.get_all_categories()
    
    for category in categories:
        label_id = gmail_service.create_label(category)
        if label_id:
            label_ids[category] = label_id
        else:
            print(f"AVISO: Não foi possível criar/obter label '{category}'")
    
    print(f"\nTotal de labels configurados: {len(label_ids)}")
    return label_ids


def process_emails(gmail_service, classifier, label_ids, max_emails=50):
    """
    Processa e organiza os e-mails da inbox
    
    Args:
        gmail_service (GmailService): Instância do serviço Gmail
        classifier (EmailClassifier): Instância do classificador
        label_ids (dict): Dicionário de IDs dos labels
        max_emails (int): Número máximo de e-mails a processar
        
    Returns:
        dict: Estatísticas do processamento
    """
    print("\n" + "="*60)
    print("PROCESSANDO E-MAILS")
    print("="*60)
    
    # Obtém ID do label INBOX
    inbox_id = gmail_service.get_label_id_by_name('INBOX')
    if not inbox_id:
        print("Erro: Não foi possível obter ID da INBOX")
        return None
    
    # Obtém mensagens da inbox
    messages = gmail_service.get_messages(max_results=max_emails, query='in:inbox')
    
    if not messages:
        print("\nNenhuma mensagem encontrada na inbox.")
        return {'total': 0, 'processed': 0, 'categorized': 0, 'errors': 0}
    
    stats = {
        'total': len(messages),
        'processed': 0,
        'categorized': 0,
        'errors': 0,
        'by_category': {category: 0 for category in classifier.get_all_categories()}
    }
    
    print(f"\nProcessando {stats['total']} mensagens...\n")
    
    for i, message in enumerate(messages, 1):
        msg_id = message['id']
        
        try:
            # Obtém detalhes da mensagem
            msg_details = gmail_service.get_message_details(msg_id)
            if not msg_details:
                stats['errors'] += 1
                continue
            
            # Extrai assunto e remetente
            subject, from_email = gmail_service.extract_subject_and_from(msg_details)
            
            # Classifica o e-mail
            categories = classifier.classify(subject, from_email)
            
            if categories:
                print(f"[{i}/{stats['total']}] Processando: {subject[:50]}...")
                print(f"   Remetente: {from_email[:50]}")
                print(f"   Categorias: {', '.join(categories)}")
                
                # Prepara IDs dos labels para adicionar
                labels_to_add = []
                for category in categories:
                    if category in label_ids:
                        labels_to_add.append(label_ids[category])
                        stats['by_category'][category] += 1
                
                # Modifica a mensagem: adiciona labels e remove da INBOX
                success = gmail_service.modify_message(
                    msg_id,
                    add_label_ids=labels_to_add,
                    remove_label_ids=[inbox_id]
                )
                
                if success:
                    stats['categorized'] += 1
                    print(f"   ✓ Organizado com sucesso!\n")
                else:
                    stats['errors'] += 1
                    print(f"   ✗ Erro ao organizar\n")
            else:
                print(f"[{i}/{stats['total']}] Sem categoria: {subject[:50]}...")
                print(f"   (E-mail não se encaixa em nenhuma regra)\n")
            
            stats['processed'] += 1
            
        except Exception as e:
            print(f"[{i}/{stats['total']}] Erro ao processar mensagem: {e}\n")
            stats['errors'] += 1
    
    return stats


def print_statistics(stats):
    """
    Exibe estatísticas do processamento
    
    Args:
        stats (dict): Dicionário com estatísticas
    """
    if not stats:
        return
    
    print("\n" + "="*60)
    print("ESTATÍSTICAS DO PROCESSAMENTO")
    print("="*60)
    print(f"Total de mensagens na inbox: {stats['total']}")
    print(f"Mensagens processadas: {stats['processed']}")
    print(f"Mensagens categorizadas: {stats['categorized']}")
    print(f"Erros encontrados: {stats['errors']}")
    
    print("\nDistribuição por categoria:")
    for category, count in stats['by_category'].items():
        if count > 0:
            print(f"  - {category}: {count}")
    
    print("="*60)


def main():
    """Função principal do programa"""
    print("="*60)
    print("SISTEMA DE ORGANIZAÇÃO AUTOMÁTICA DE E-MAILS")
    print("="*60)
    
    # Inicializa o serviço do Gmail
    gmail_service = GmailService()
    
    # Autentica
    print("\nRealizando autenticação...")
    if not gmail_service.authenticate():
        print("\nErro: Não foi possível autenticar. Verifique suas credenciais.")
        sys.exit(1)
    
    # Inicializa o classificador
    classifier = EmailClassifier()
    
    # Configura os labels
    label_ids = setup_labels(gmail_service, classifier)
    
    if not label_ids:
        print("\nErro: Não foi possível configurar os labels.")
        sys.exit(1)
    
    # Processa os e-mails
    stats = process_emails(gmail_service, classifier, label_ids, max_emails=50)
    
    # Exibe estatísticas
    print_statistics(stats)
    
    print("\n✓ Processamento concluído com sucesso!")
    print("\nDica: Execute este script regularmente para manter seus e-mails organizados.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProcessamento interrompido pelo usuário.")
        sys.exit(0)
    except Exception as e:
        print(f"\n\nErro inesperado: {e}")
        sys.exit(1)
