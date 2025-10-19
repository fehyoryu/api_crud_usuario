import re
from datetime import datetime

class Validador:
    """
        Classe responsável para verificar se o
        nome completo, email, celular e data são válidos
    """

    # quantidade mínima para nome é 3 caracteres
    MIN_NOME_CHAR = 3

    @staticmethod
    def validar_nome(nome):
        """
            Responsável por verificar se o nome é válido
            utilizando uma regex que aceita apenas caracteres (rejeita números)
            tendo, pelo menos, 3 caracteres - Exemplo de nome válido: Ana
        """
        regex = r'^[^0-9]{3,}$'
        # ^[0-9] -> aceita qualquer caracter que não seja numérico
        # {3,} -> mínimo de 3 caracteres
        return (re.fullmatch(regex, nome)) is not None 

    @staticmethod
    def check_nome(nome):
        """
            Levanta um erro caso o nome seja inválido.
            Utilizado como resposta no json da API
        """
        if not Validador.validar_nome(nome):
            raise ValueError("Nome inválido. Deve conter, no mínimo, 3 caracteres e não pode ter números")

    @staticmethod
    def validar_email(email):
        """
        Responsável por validar se é um email válido - apenas a string sem
        verificar via DNS. Retorna um booleano
        """
        regex = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,7}\b'
        return (re.fullmatch(regex, email)) is not None

    @staticmethod
    def check_email(email):
        """
            Levanta um erro caso o email seja inválido.
            Utilizado como resposta no json da API
        """
        if not Validador.validar_email(email):
            raise ValueError('Email inválido!')


    
    @staticmethod
    def validar_celular(num_celular):
        """
        Responsável por validar se a entrada é um celular válido aceitando apenas
        números. Como entrada, pode receber um número de celular no padrão E.164
        tendo como primeiro digíto '+' seguido do código do país (até 3 digítos),
        código da área (DDD) e o número do celular
        Exemplo: (11) 95025-1252 teria a entrada como 11950251252 ou +5511950251252
        """
        regex = r'^\+?\d{10,15}+$'
        return re.fullmatch(regex, num_celular) is not None
            # raise ValueError('Número de celular inválido')
    
    @staticmethod
    def check_celular(num_celular):
        """
            Levanta um erro caso o número de celular seja inválido.
            Utilizado como resposta no json da API
        """
        if not Validador.validar_celular(num_celular):
            raise ValueError('Número de celular inválido')
        
        
    @staticmethod
    def validar_data(data_):
        """
        Responsável por validar se a data é válida.
        Aceita os formatos dd/mm/aaaa ou aaaa-mm-dd (iso)
        """
        # regex = r'^(?:\d{4}-\d{2}-\d{2}|\d{2}/\d{2}/\d{4})$'
        # \d{4}-\d{2}-\d{2} -> formato aaaa-mm-dd
        # \d{2}/\d{2}/\d{4} -> formato dd/mm/aaaa

        # o regex valida apenas o formato, mas ainda é necessário
        # verificar se é uma data real - Ex: 29/02/2025 não existe
        # if not re.fullmatch(regex, data_):
            # raise ValueError("Formato de data inválido. Formatos válidos: dd/mm/aaaa ou aaaa-mm-dd")
            # return False
        # verifica o formato de entrada para definir
        # if '/' in data_:
        #     formato_data = "%d/%m/%Y"
        # else:
        #     formato_data = "%Y-%m-%d"
        formatos = [
            '%Y-%m-%d',
            '%Y%m%d',
            '%d/%m/%Y',
            '%d.%m.%Y'
        ]
        for formato_data in formatos:
            try:
                datetime.strptime(str(data_), formato_data)
                return True
            except ValueError:
                continue
        return False
        
        
    @staticmethod
    def check_data(data_):
        if not Validador.validar_data(data_):
            raise ValueError("Data inválida. Verifique se é uma data válida no formato dd/mm/aaaa ou yyyy-mm-dd")

    def check_atributos_json(input_json):
        entrada_esperada = [
            'nome_completo',
            'idade',
            'email',
            'celular'
        ]

        campos_ausentes = [campo for campo in entrada_esperada if campo not in input_json ]

        if campos_ausentes:
            return {
                "menssagem" : "O corpo da requisição não foi lido da forma esperada",
                "detalhes" : f"Está faltando os campos {campos_ausentes}"
            }