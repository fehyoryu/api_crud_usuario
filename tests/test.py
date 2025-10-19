# import pytest
import requests

BASE_URL = 'http://127.0.0.1:5000'

def test_get_lista_usuarios_vazio():
    """
        Quando não há usuários cadastrados na tabela,
        deve retornar http = 404 e a mensagem 'Não há usuários cadastrados'
    """
    resposta = requests.get(
        url=f"{BASE_URL}/users"
    )

    assert resposta.status_code == 404

    dados = resposta.json()

    # validar se a resposta inclui o atributo "mensagem"
    assert "mensagem" in dados

    assert dados.get("mensagem") == "Não há usuários cadastrados"


# Operacoes POST

def test_post_usario_nome_invalido():
    """
        Faz operação de POST onde o atributo "email" está fora do padrão.
        Por conta disso, deve retornar http = 400 (no momento está 500)
    """
    novo_usuario = {
        "nome_completo" : "teste2325",
        "celular" : "+55 11 93135-3254",
        "email": "teste@teste.com",
        "dt_nascimento": "01/01/1999"
    }

    resposta = requests.post(
        url=f"{BASE_URL}/users",
        json= novo_usuario
    )

    assert resposta.status_code == 400

    dados = resposta.json()

    assert "erro" in dados
    assert dados.get("erro") == "Nome inválido. Deve conter, no mínimo, 3 caracteres e não pode ter números"


def test_post_usario_email_invalido():
    """
        Faz operação de POST onde o atributo "email" está fora do padrão.
        Por conta disso, deve retornar http = 400 (no momento está 500)
    """
    novo_usuario = {
        "nome_completo" : "teste",
        "celular" : "+55 11 93135-3254",
        "email": "teste@teste",
        "dt_nascimento": "01/01/1999"
    }

    resposta = requests.post(
        url=f"{BASE_URL}/users",
        json= novo_usuario
    )

    assert resposta.status_code == 400

    dados = resposta.json()

    assert "erro" in dados
    assert dados.get("erro") == "Email inválido"

def test_post_usario_celular_invalido():
    """
        Faz operação de POST onde o atributo "celular" está fora do padrão E.164
        (acima de 15 digítos numéricos)\n
        Por conta disso, deve retornar http = 400 (no momento está 500)
        \n O valor de entrada pode ser no formato usando ddd =11
        +55 11 9xxxx-xxxx
        (11) 9xxxx-xxx
        11 xxxx-xxxx
    """
    novo_usuario = {
        "nome_completo" : "teste",
        "celular" : "+55 11 93135-32543254",
        "email": "teste@teste.com",
        "dt_nascimento": "01/01/1999"
    }

    resposta = requests.post(
        url=f"{BASE_URL}/users",
        json= novo_usuario
    )

    assert resposta.status_code == 400

    dados = resposta.json()

    assert "erro" in dados
    assert dados.get("erro") == "Número de celular inválido"

def test_post_usario_dt_nasc_invalido():
    """
        Faz operação de POST onde o atributo "dt_nascimento"
        não é uma data válida.
        Deve retornar status_code == 400
        Aceita os formatos de data aaaa-mm-dd ou dd/mm/aaaa
    """
    novo_usuario = {
        "nome_completo" : "teste",
        "celular" : "+55 11 93135-3254",
        "email": "teste@teste.com",
        "dt_nascimento": "32/01/1999"
    }

    resposta = requests.post(
        url=f"{BASE_URL}/users",
        json= novo_usuario
    )

    assert resposta.status_code == 400

    dados = resposta.json()

    assert "erro" in dados
    assert dados.get("erro") == "Data inválida. Verifique se é uma data válida no formato dd/mm/aaaa ou yyyy-mm-dd"


def test_post_usario():
    """"
        Responsável por realizar um cadastro de teste com sucesso
    """
    novo_usuario = {
        "nome_completo" : "teste",
        "celular" : "+55 11 93135-3254",
        "email": "teste@teste.com",
        "dt_nascimento": "01/01/1999"
    }

    resposta = requests.post(
        url=f"{BASE_URL}/users",
        json=novo_usuario
    )
    
    assert resposta.status_code == 201

    dados = resposta.json()
    # validar se a resposta inclui o atributo "mensagem"
    assert "mensagem" in dados

def test_post_email_duplicado():
    """"
        Verifica o tratamento de erro referente
        a duplicidade de valores do email - violação de integridade da constraint unique
    """
    novo_usuario = {
        "nome_completo" : "Novo teste",
        "celular" : "+55 11 93135-3253",
        "email": "teste@teste.com",
        "dt_nascimento": "01/01/1999"
    }

    resposta = requests.post(
        url=f"{BASE_URL}/users",
        json=novo_usuario
    )
    
    assert resposta.status_code == 409

    dados = resposta.json()
    # validar se a resposta inclui o atributo "mensagem"
    assert "erro" in dados

    assert dados.get("erro") == "UNIQUE constraint failed: tb_usuario.desc_email"

def test_post_celular_duplicado():
    """"
        Verifica o tratamento de erro referente
        a duplicidade de valores do celular - violação de integridade da constraint unique
    """
    novo_usuario = {
        "celular": "+55 11 93135-3254",
        "dt_nascimento": "1999-01-31",
        "email": "contato@teste.com",
        "nome_completo": "Novo Teste"
    }

    resposta = requests.post(
        url=f"{BASE_URL}/users",
        json=novo_usuario
    )
    assert resposta.status_code == 409

    dados = resposta.json()
    # validar se a resposta inclui o atributo "mensagem"
    assert "erro" in dados

    assert dados.get("erro") == "UNIQUE constraint failed: tb_usuario.desc_celular"

# Operacoes GET


def test_get_lista_usuarios():
    """
        Quando há usuários cadastrados na tabela,
        deve retornar http = 200 e uma lista de usuários com os atributos
        celular, dt_nascimento, id, nome_completo
    """
    resposta = requests.get(
        url=f"{BASE_URL}/users"
    )

    assert resposta.status_code == 200

    dados = resposta.json()

    # validar se recebeu uma lista
    assert isinstance(dados, list)
    # validar se a resposta inclui o atributo "mensagem"
    assert "celular" in dados[0]
    assert "dt_nascimento" in dados[0]
    assert "email" in dados[0]
    assert "id" in dados[0]
    assert "nome_completo" in dados[0]

def test_get_usuario_especifico():
    """
        Faz a requisição para verificar os dados
        referente ao usuário de id = 1 (cadastro feito anteriormente)
    """
    resposta = requests.get(
        url=f"{BASE_URL}/users/1"
    )

    assert resposta.status_code == 200

    dados = resposta.json()

    # validar se a resposta inclui o atributo "mensagem"
    assert "celular" in dados
    assert "dt_nascimento" in dados
    assert "email" in dados
    assert "id" in dados
    assert "nome_completo" in dados

def test_get_usuario_especifico_nao_encontrado():
    """
        Faz a requisição para verificar os dados
        referente ao usuário de id = 0
        Como não existe, deve retornar http = 404
    """
    resposta = requests.get(
        url=f"{BASE_URL}/users/0"
    )

    assert resposta.status_code == 404

    dados = resposta.json()
    assert "erro" in dados

    assert dados.get("erro") == "Usuário não encontrado"

# Operacoes PUT
def test_put_usuario():
    """
        Atualizacao dos dados do usuario id=1
        Deve retornar status code == 200
    """
    novo_usuario = {
        "nome_completo" : "Teste Update",
        "celular" : "+55 11 93135-3254",
        "email": "teste@teste.com",
        "dt_nascimento": "01/01/1999"
    }

    resposta = requests.put(
        url=f"{BASE_URL}/users/1",
        json=novo_usuario
    )
    
    assert resposta.status_code == 200

    dados = resposta.json()

    assert dados.get("mensagem") == "Usuário atualizado!"

def test_put_usuario_dt_nascimento_invalida():
    """
        Verifica se o tratamento de erro para data de nascimento que não existe
        está funcional na operação PUT
    """
    usuario = {
        "celular": "(11)96079-7132",
        "dt_nascimento": "2025-08-32",
        "email": "contato@teste.com",
        "nome_completo": "Natsuki"
    }

    resposta = requests.put(
        url=f"{BASE_URL}/users/1",
        json=usuario
    )

    assert resposta.status_code == 400
    dados = resposta.json()

    assert dados.get("erro") == "Data inválida. Verifique se é uma data válida no formato dd/mm/aaaa ou yyyy-mm-dd"

def test_put_usuario_dt_nascimento_invalida():
    """
        Verifica se o tratamento de erro para data de nascimento que não existe
        está funcional na operação PUT
    """
    usuario = {
        "celular": "(11)96079-7132",
        "dt_nascimento": "2025-08-32",
        "email": "contato@teste.com",
        "nome_completo": "Natsuki"
    }

    resposta = requests.put(
        url=f"{BASE_URL}/users/1",
        json=usuario
    )

    assert resposta.status_code == 400
    dados = resposta.json()

    assert dados.get("erro") == "Data inválida. Verifique se é uma data válida no formato dd/mm/aaaa ou yyyy-mm-dd"

def test_put_usuario_nome_invalido():
    """
        Verifica se o tratamento de erro para nome inválido (menor que 3 caracteres ou que possui números)
        está funcional na operação PUT
    """
    usuario = {
        "celular": "(11)96079-7132",
        "dt_nascimento": "2025-08-32",
        "email": "contato@teste.com",
        "nome_completo": "Natsuki3"
    }

    resposta = requests.put(
        url=f"{BASE_URL}/users/1",
        json=usuario
    )

# verificacao com nome com numeros
    assert resposta.status_code == 400
    dados = resposta.json()

    assert dados.get("erro") == "Nome inválido. Deve conter, no mínimo, 3 caracteres e não pode ter números"
# verificacao com nome menor que 3 caracteres

    usuario = {
        "celular": "(11)96079-7132",
        "dt_nascimento": "2025-08-31",
        "email": "contato@teste.com",
        "nome_completo": "Na"
    }

    resposta = requests.put(
        url=f"{BASE_URL}/users/1",
        json=usuario
    )

    assert resposta.status_code == 400
    dados = resposta.json()

    assert dados.get("erro") == "Nome inválido. Deve conter, no mínimo, 3 caracteres e não pode ter números"

def test_put_usuario_celular_invalido():
    """
        Verifica se o tratamento de erro para um numero de celular fora do padrão
        está funcional na operação PUT
    """
    usuario = {
        "celular": "(11)96079-7132534675234",
        "dt_nascimento": "2025-08-31",
        "email": "contato@teste.com",
        "nome_completo": "Natsuki"
    }

    resposta = requests.put(
        url=f"{BASE_URL}/users/1",
        json=usuario
    )

    assert resposta.status_code == 400
    dados = resposta.json()

    assert dados.get("erro") == "Número de celular inválido"

def test_put_usuario_email_invalido():
    """
        Verifica se o tratamento de erro para email fora do padrão
        está funcional na operação PUT
    """
    usuario = {
        "celular": "(11)96079-1243",
        "dt_nascimento": "2025-08-31",
        "email": "contato@testecom",
        "nome_completo": "Natsuki"
    }

    resposta = requests.put(
        url=f"{BASE_URL}/users/1",
        json=usuario
    )

    assert resposta.status_code == 400
    dados = resposta.json()

    assert dados.get("erro") == "Email inválido"


def test_put_usuario_email_duplicado():
    """"
        Verifica o tratamento de erro referente
        a duplicidade de valores do email - violação de integridade da constraint unique -
        na requisição PUT
    """
    novo_usuario = {
        "nome_completo" : "Novo teste",
        "celular" : "(11) 99999-9999",
        "email": "teste_2@teste.com",
        "dt_nascimento": "01/01/1999"
    }

    # adiciona novo usuário para realizar o teste de
    # email duplicado na sequência

    resposta = requests.post(
        url=f"{BASE_URL}/users",
        json=novo_usuario
    )
    assert resposta.status_code == 201


    resposta = requests.put(
        url=f"{BASE_URL}/users/1",
        json= {
             "nome_completo" : "teste",
                "celular" : "+55 11 93135-3254",
                "email" : novo_usuario.get("email"),
                "dt_nascimento": "01/01/1999"
        }
    )

    
    assert resposta.status_code == 409

    dados = resposta.json()
    assert dados.get("erro") == "UNIQUE constraint failed: tb_usuario.desc_email"

def test_put_usuario_celular_duplicado():
    """"
        Verifica o tratamento de erro referente
        a duplicidade de valores do celular - violação de integridade da constraint unique -
        na requisição PUT
    """
    novo_usuario = {
        "nome_completo" : "Novo teste",
        "celular" : "(11) 99999-9999",
        "email": "teste@teste.com",
        "dt_nascimento": "01/01/1999"
    }

    resposta = requests.put(
        url=f"{BASE_URL}/users/1",
        json= {
             "nome_completo" : "teste",
                "celular" : novo_usuario.get("celular"),
                "email": "teste@teste.com",
                "dt_nascimento": "01/01/1999"
        }
    )

    
    assert resposta.status_code == 409

    dados = resposta.json()
    assert dados.get("erro") == "UNIQUE constraint failed: tb_usuario.desc_celular"


# Operacoes DELETE

def test_delete_usuario():
    """
        Deleta o usuário de id = 1
        criado pelo método test_post_usario()
    """
    resposta = requests.delete(
        url=f"{BASE_URL}/users/1"
    )

    assert resposta.status_code == 200
    dados = resposta.json()
    assert dados.get("mensagem") == "Usuário deletado!"

def test_delete_usuario_nao_encontrado():
    """
        Deleta o usuário de id = 1
        Como o teste anterior fez a delecao,
        esse novo teste retornará 404 
    """
    resposta = requests.delete(
        url=f"{BASE_URL}/users/1"
    )

    assert resposta.status_code == 404
    dados = resposta.json()
    assert dados.get("erro") == "Usuário não encontrado"

    resposta = requests.delete(
        url=f"{BASE_URL}/users/2"
    )