from flask import Flask, request, jsonify
from models.db_usuario import DB, UsuarioNaoEncontrado
from models.usuario import Usuario
from sqlite3 import IntegrityError

app = Flask(__name__)
user_db = DB('./database/usuario.db')

@app.route


@app.route('/users', methods=['POST'])
def cria_usuario():
    try:
        data = request.get_json()
    # se houver algum campo do usuario nao vier, dara erro
        usuario = Usuario(
            nome_completo = data.get("nome_completo"),
            dt_nascimento = data.get("dt_nascimento"),
            email = data.get("email"),
            celular = data.get("celular")
        )
        user_db.add_usuario(usuario)
        return jsonify({"mensagem": "usuario criado com sucesso",}),201
    
    except IntegrityError as e:
        return jsonify({"erro": str(e)}), 409
    
    except ValueError as e:
        return jsonify({"erro": str(e)}),400

    except Exception as e:
        return jsonify({"erro": str(e)}), 500

@app.route('/users', methods=['GET'])
def retorna_lista_usuarios():
    try:
        usuarios = []
        for u in user_db.get_usuarios():
            usuarios.append( Usuario.from_get_usuario(u).to_dict() )

        if len(usuarios) > 0:
            return jsonify(usuarios)
        else:
            return jsonify({"mensagem": "Não há usuários cadastrados"}),404
    except UsuarioNaoEncontrado as e:
        return jsonify({'erro': str(e)}), 404

@app.route('/users/<int:id>', methods=['GET'])
def retorna_usuario(id):
    try:
        usuario = Usuario.from_get_usuario(
            user_db.get_usuario(id)
        )
        return jsonify(usuario.to_dict())
    except UsuarioNaoEncontrado as e:
        return jsonify({"erro": "Usuário não encontrado"}), 404
    except Exception as e:
        return jsonify({"erro": "erro interno no servidor", "mensagem": str(e)}),500

@app.route('/users/<int:id>', methods=['PUT'])
def atualiza_usuario(id):
    try:
        usuario = Usuario.from_get_usuario(
            user_db.get_usuario(id)
        )

        if not usuario:
            return jsonify({
                "mensagem": "Usuário não encontrado"
            }),404
        
        data = request.get_json()

        # atualiza campos

        usuario.set_nome_completo(
            data.get("nome_completo", usuario.get_nome_completo())
        )
        usuario.set_email(
            data.get("email", usuario.get_email())
        )
        usuario.set_celular(
            data.get("celular", usuario.get_celular())
        )
        usuario.set_dt_nascimento(
            data.get("dt_nascimento", usuario.get_dt_nascimento())
        )

        user_db.update_usuario(
            user_id=id,
            usuario= usuario
        )

        return jsonify({"mensagem": "Usuário atualizado!"})
    except ValueError as e:
        return jsonify({"erro": str(e)}),400
    
    except IntegrityError as e:
        return jsonify({"erro": str(e)}), 409
    
    except UsuarioNaoEncontrado:
        return jsonify({"erro": "Usuário não encontrado"}), 404
    
    except Exception as e:
        return jsonify({"erro": "Erro interno do servidor", "mensagem": str(e)}),500

@app.route("/users/<int:id>", methods=['DELETE'])
def deleta_usuario(id):
    try:
        usuario = Usuario.from_get_usuario(
            user_db.get_usuario(id)
        )

        if not usuario:
            return jsonify({
                "mensagem": "Usuário não encontrado"
            }),404
        
        user_db.delete_usuario(id)
        return jsonify({"mensagem": "Usuário deletado!"})
    except UsuarioNaoEncontrado:
        return jsonify({"erro": "Usuário não encontrado"}), 404
    except Exception as e:
        return jsonify({"erro": "Problema interno do servidor", "mensagem": str(e)}), 500
    

if __name__ == '__main__':
    user_db.init_db()
    app.run(debug=True)