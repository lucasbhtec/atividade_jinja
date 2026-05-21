from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def pagina_inicial():
   
    meu_nome = "Lucas"
    minha_idade = 25
    dados_usuario = {"nome": "Dudu", "email": "duducotemig@email.com"}
    lista_de_alunos = ["Dudu", "Tusão", "yslan", "Fernanda"]
    nota_tirada = 8.5 

    
    return render_template(
        'index.html',
        nome=meu_nome,
        idade=minha_idade,
        usuario=dados_usuario,
        alunos=lista_de_alunos,
        nota=nota_tirada
    )

if __name__ == '__main__':
    app.run(debug=True)