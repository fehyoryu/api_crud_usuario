from datetime import datetime

class Utils:
    """
    Responsável por métodos úteis como: limpeza do cep,
    número do celular, conversão de data, etc.
    """

    @staticmethod
    def converte_data(data):
        formatos = [
            '%Y-%m-%d',
            '%Y%m%d',
            '%d/%m/%Y',
            '%d.%m.%Y',
        ]

        for formato in formatos:
            try:
                return datetime.strptime(data,formato).strftime('%Y-%m-%d')
            except ValueError:
                continue
        raise ValueError(f"Formato da data {data} inválido. Esperava no formato yyyy-mm-dd ou dd/mm/aaaa")

    @staticmethod
    def limpa_digitos(num : str) -> str:
        """
            Responsável por remover caracteres que não são dígitos
            \nExemplos:
            celular (11)93254-6464 -> 11932546464\n
            cep: 04099-000 -> 04099000
        """
        return ''.join(filter(str.isdigit, num))