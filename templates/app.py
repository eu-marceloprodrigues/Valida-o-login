# -> Importando biblioteca
import sys
import os 
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from flask import Flask, render_template, request, redirect, url_for, flash
from methods.valida_login import validacao_de_login

app = Flask(__name__, template_folder='C:/Users/USUARIO/OneDrive/Área de Trabalho/Sistema Login/templates/index.html')

# Pagina principal
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        log = request.form['login']
        senha = request.form['senha']

        validacao_de_login(log, senha)

        if validacao_de_login(log, senha):
            flash('Login realizado com sucesso!', 'success')
            return redirect(url_for('templates\home_page.html'))
        else:
            flash('Usuário ou senha incorretos. Tente novamente.', 'danger')

    return render_template('index.html')


if __name__ == '__main__':
    app.run(debug=True)

