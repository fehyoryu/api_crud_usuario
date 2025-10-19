# utilizando import relativo. É igual a /models.validador
from .validador import Validador
from .utils import Utils


class Usuario():
    def __init__(
        self,
        id = None,
        nome_completo = None,
        dt_nascimento = None,
        email = None,
        celular = None
    ):
        self._id = id
        self._nome_completo = None
        self._dt_nascimento = None
        self._email = None
        self._celular = None
    # Os campos abaixo possuem validacoes nos setters
    # No momento, ficam None caso a validacao retorne False
        self.set_nome_completo(nome_completo)
        self.set_dt_nascimento(dt_nascimento)
        self.set_email(email)
        self.set_celular(celular)

# Id
    def get_id(self):
        return self._id

# nome_completo
    def get_nome_completo(self):
        return self._nome_completo
    
    def set_nome_completo(self, nome_completo):
        if Validador.validar_nome(nome_completo):
            self._nome_completo = nome_completo
        else:
            raise ValueError("Nome inválido. Deve conter, no mínimo, 3 caracteres e não pode ter números")

# dt_nascimento
    def get_dt_nascimento(self):
        return self._dt_nascimento
    
    def set_dt_nascimento(self, dt_nascimento):
        if Validador.validar_data(dt_nascimento):
            self._dt_nascimento = Utils.converte_data(dt_nascimento)
        else:
            raise ValueError("Data inválida. Verifique se é uma data válida no formato dd/mm/aaaa ou yyyy-mm-dd")
# Email
    def get_email(self):
        return self._email

    def set_email(self, email):
        if (Validador.validar_email(email)):
            self._email = email
        else:
            raise ValueError("Email inválido")
        

# celular
    def get_celular(self):
        return self._celular

    def set_celular(self, celular):
        num_celular = Utils.limpa_digitos(celular)
        if Validador.validar_celular(num_celular):
            self._celular = num_celular
        else:
            raise ValueError('Número de celular inválido')

    def to_dict(self):
        return {
            'id': self.get_id(),
            'nome_completo': self.get_nome_completo(),
            'dt_nascimento': self.get_dt_nascimento(),
            'email': self.get_email(),
            'celular': self.get_celular(),
        }
    
    @classmethod
    def from_get_usuario(cls, lista):
        """Função responsável por transformar a lista retornada
            do banco de dados em um objeto Usuario
        """
        return cls(
            id = lista[0],
            nome_completo = lista[1],
            dt_nascimento = lista[2],
            email = lista[3],
            celular = lista[4]
        )
