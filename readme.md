# Sobre o projeto

O projeto é uma API de cadastro de usuários em um banco de dados SQLite construído com Flask.


## Utilizando o projeto

Para testar o projeto, basta:

1. clonar o repositório ou baixar como zip e extrair os arquivos

2. Criar um ambiente virtual abrindo o prompt de comando na raiz do projeto e digitando o comando abaixo (se for no Windows)
```cmd
python -m venv venv
```

3. Ative o ambiente virtual
```cmd
venv\Scripts\activate
```
4. Ainda no cmd, instale as dependências
```
pip install -r requirements.txt
```

5. Execute o programa app.py no cmd
```cmd
python app.py
```
6. Como não há um frontend, as requisições podem ser feitas utilizando o postman. Mais abaixo no documento há informações sobre os endpoints da API


## Estrutura do projeto

Na pasta **models** temos os arquivos:

| arquivo | descrição |
| ------- | --------- |
| db_usuarios.py | Classe responsável pelas operações no banco de dados. O banco de dados fica armazenado na pasta **database** |
| validador.py | Classe responsável pelas validações de email, data e número de celular |
| usuario.py | <p>Classe que serve de interface entre o banco de dados e a API. </br> Faz uso da classe Validador para garantir a integridade dos dados que serão inseridos no banco de dados </p> |
| utils.py | Classe com métodos que podem ser úteis no projeto - transformação de string para data, como exemplo |

___________

### Banco de dados

No momento, foi criado apenas a tabela tb_usuario com a estrutura abaixo.
O arquivo do banco de dados fica armazenado **database\usuario.db**
- id int (PK),
- nome completo string not null
- dt_nascimento string not null
- desc_email string unique
- desc_celular string unique


### Testes Unitário


Os testes unitários estão no arquivo **tests\test.py** e possui 20 testes.
No resumo, é testado:  
1. Casos de sucesso da operação POST
2. Teste de integridade do banco de dados ao tentar cadastrar/atualizar um email duplicado
3. Teste de integridade do banco de dados ao tentar cadastrar/atualizar um celular duplicado
4. Tentativa de inserir dados fora do padrão (data que não existe, email fora do padrão e número de celular fora do padrão E.164)
5. Atualização dos dados de um usuário específico
6. Listar todos os usuários cadastrados
7. Obter dados de um usuário específico
6. Deleção de um usuário específico


## Sobre a API

API com operações CRUD (Create, Read, Update e Delete) para uma entidade usuário com os dados armazenados em um banco de dados SQLite

Os endpoints da API Sâo:

### POST : {BASE_URL}/users - Cadastrar usuário
Cria um novo usuário ao enviar um objeto json


| atributo | tipo  | Obrigatório  | Descrição  |
| ------------- | ------------- | ----- | ------- |
| nome_completo | string | Sim | Nome do usuário. Mínimo de 3 caracteres sem números |
| dt_nascimento | string | Sim | Data de nascimento do usuário. Aceita os formatos dd/mm/aaaa ou aaaa-mm-dd |
| email | string | Sim | Endereço de email. Não aceita valores já cadastrados no banco de dados. 
| celular | String | Sim | <p>Número do celular no padrão E.164 na qual aceita entre 10 e 15 números. A entrada pode ser apenas números ou formatada.<br> Exemplos: +55 11 99999-9999, (11) 99999-9999, 011 9999-9999</p> |

Exemplo de request POST:
```json
{
  "nome_completo": "Ana Paula",
  "email": "ana.paula@exemplo.com",
  "dt_nascimento": "15/05/1995",
  "celular": "+55 11 98765-4321"
}
```

##### Respostas POST {BASE_URL}/users
As respostas do servidor para a requisição post no endpoint {BASE_URL}/users são:


| Status Code | Status da Operação | Descrição | Exemplo de resposta |
| ----------- | ------------------ | --------- | ------------------- |
| 201 | Sucesso | Usuário criado com sucesso | {"mensagem": "usuario criado com sucesso"} |
| 400 | Erro | <p> Entrada de dados inválida. </br> Pode ocorrer devido a inserção de um email inválido, número de celular fora do padrão e/ou uma data que não existe </p> | <p>{"erro": "Email inválido"} </br> {"erro": "Data inválida. Verifique se é uma data válida no formato dd/mm/aaaa ou yyyy-mm-dd"} </br> {"erro": "Número de celular inválido"} </p>
| 409 | Erro | <p>Violação de integridade do banco de dados.<br> Pode ocorrer pois o email ou número de celular enviados já foram cadastrados </p> | {"erro" : "UNIQUE constraint failed: tb_usuario.desc_celular" } |
| 500 | Erro | Erro interno do servidor. Pode ocorrer, por exemplo, ao não encontrar um dos atributos necessários no json | {"erro": "expected string or bytes-like object, got 'NoneType'"} |

### GET : {BASE_URL}/users - Obter dados de todos os usuários

Nesse endpoint, é retornado uma lista com os dados de todos os usuários cadastrados.
Exemplo de retorno
```json
[
    {
        "celular": "5511931354354",
        "dt_nascimento": "1999-01-31",
        "email": "contato@teste.com",
        "id": 1,
        "nome_completo": "Novo Teste"
    },
    {
        "celular": "1412435426",
        "dt_nascimento": "2019-08-31",
        "email": "contato@natsuki.com",
        "id": 2,
        "nome_completo": "Natsuki"
    }
]
```
##### Respostas GET {BASE_URL}/users

As respostas do servidor para a requisição get no endpoint {BASE_URL}/users são:


| Status code | Status da operação | Descrição |
|------------ | ------------------ | --------- |
| 200 | Sucesso | Retorna a lista de todos os usuários cadastrados |
| 404 | Erro | Não há usuários registrados na tabela | 

### GET {BASE_URL}/users/{id}

Retorna os dados do usuário especificado pelo parâmetro **id** no formato json.  
Exemplo de uso **{BASE_URL}/users/1**

```json
{
    "celular": "5511931354354",
    "dt_nascimento": "1999-01-31",
    "email": "contato@teste.com",
    "id": 1,
    "nome_completo": "Novo Teste"
}
```

##### Respostas GET {BASE_URL}/users/{id}

Os códigos de resposta para essa requisição são:

| Status code | Status da operação | Descrição |
|------------ | ------------------ | --------- |
| 200 | Sucesso | Retorna um json, conforme exemplo acima, com os dados do usuário específicado |
| 404 | Erro | Usuário não encontrado na tabela |

### PUT {BASE_URL}/users/{id}

Atualiza todos os atributos do usuário especificado pelo parâmetro **id**.  
Exemplo de uso **{BASE_URL}/users/1**

```json
// Situação antes da atualiação
{
    "celular": "5511931354354",
    "dt_nascimento": "1999-01-31",
    "email": "contato@teste.com",
    "nome_completo": "Novo Teste"
}
// json enviado via put
{
    "celular": "(11) 91242-3456",
    "dt_nascimento": "01/08/2000",
    "email": "contato@ph.com",
    "nome_completo": "Paulo Henrique"
}

// json retornado pelo get -> users/1 após a atualização
{
    "celular": "11912423456",
    "dt_nascimento": "2000-08-01",
    "email": "contato@ph.com",
    "id": 1,
    "nome_completo": "Paulo Henrique"
}

```

##### Respostas PUT {BASE_URL}/users/{id}

Os códigos de resposta para essa requisição são:

| Status code | Status da operação | Descrição |
|------------ | ------------------ | --------- |
| 200 | Sucesso | Operação realizada com sucesso. Usuário foi atualizado! |
| 400 | Erro | <p> Entrada de dados inválida. </br> Pode ocorrer devido a inserção de um email inválido, número de celular fora do padrão e/ou uma data que não existe </p>
| 404 | Erro | Usuário não encontrado na tabela |
| 409 | Erro | Problema de integridade na tabela. Pode ocorrer ao tentar utilizar um email e/ou celular já cadastrado para outro usuário |



### DELETE {BASE_URL}/users/{id}

Deleta o usuário específicado pelo **id** caso esteja cadastrado na tabela.
Exemplo de uso **DELETE {BASE_URL}/users/1**

Em caso de sucesso retorna o json abaixo

```json
{
    "mensagem": "Usuário deletado!"
}
```


##### Respostas PUT {BASE_URL}/users/{id}

| Status code | Status da operação | Descrição |
|------------ | ------------------ | --------- |
| 200 | Sucesso | Usuário removido do banco de dados |
| 404 | Erro | Usuário não encontrado na tabela |