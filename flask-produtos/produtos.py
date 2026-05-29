from flask import Flask, render_template, request, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy
from config import Config
import pandas as pd
import os

app = Flask(__name__)
app.config.from_object(Config)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-only-change-in-production')
db = SQLAlchemy(app)

class Produto(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    quantidade = db.Column(db.Integer, nullable=False)
    valor = db.Column(db.Float, nullable=False)

@app.route('/', methods=['GET', 'POST'])
def index():
    print("Index route accessed")
    
    # Verificar se o upload já foi feito
    if 'file_uploaded' not in session or not session['file_uploaded']:
        return redirect(url_for('upload'))

    if request.method == 'POST':
        produto_filtro = request.form.get('produto', '')
        print(f"Produto filtro: {produto_filtro}")
        resultados = Produto.query.filter(Produto.nome.ilike(f'%{produto_filtro}%')).all()
        print(f"Resultados: {resultados}")
        return render_template('resultados.html', produto=produto_filtro, resultados=resultados)

    # Se o upload já foi feito, exibe a página de pesquisa
    return render_template('index.html')  # Página de pesquisa de produtos

@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if request.method == 'POST':
        if 'file' not in request.files:
            print("No file part")
            return redirect(url_for('upload'))
        file = request.files['file']
        if file.filename == '':
            print("No selected file")
            return redirect(url_for('upload'))
        if file and file.filename.endswith('.xlsx'):
            filepath = os.path.join('uploads', file.filename)
            file.save(filepath)
            print(f"File saved to {filepath}")

            # Carregar e processar o arquivo Excel
            df = pd.read_excel(filepath)
            df.columns = df.columns.str.strip()

            # Garantir que as colunas são as corretas
            df = df[['Unnamed: 1', 'Unnamed: 3', 'Unnamed: 4']]
            df.columns = ['Nome', 'Quantidade', 'Valor']

            # Limpar e converter valores
            df['Quantidade'] = pd.to_numeric(df['Quantidade'], errors='coerce').fillna(0).astype(int)
            df['Valor'] = df['Valor'].str.replace('R\$ ', '', regex=True).str.replace('.', '', regex=True).str.replace(',', '.', regex=True)
            df['Valor'] = pd.to_numeric(df['Valor'], errors='coerce').fillna(0.0)

            # Atualizar o banco de dados
            for _, row in df.iterrows():
                produto = Produto.query.filter_by(nome=row['Nome']).first()
                if produto:
                    produto.quantidade += row['Quantidade']
                    produto.valor = row['Valor']
                else:
                    produto = Produto(nome=row['Nome'], quantidade=row['Quantidade'], valor=row['Valor'])
                    db.session.add(produto)

            try:
                db.session.commit()
                print("Upload and database update successful")
                session['file_uploaded'] = True  # Marcar que o upload foi realizado
            except Exception as e:
                db.session.rollback()
                print(f"Error: {e}")
            
            # Redireciona para a página de pesquisa de produtos
            return redirect(url_for('index'))

    return render_template('upload.html')

@app.route('/refazer_upload', methods=['POST'])
def refazer_upload():
    print("Refazer upload route accessed")
    session['file_uploaded'] = False  # Resetar o estado de upload
    # Redireciona para a página de upload
    return redirect(url_for('upload'))

def reset_database():
    print("Resetting the database")
    db.drop_all()
    db.create_all()
    print("Database reset complete")

if __name__ == '__main__':
    if not os.path.exists('uploads'):
        os.makedirs('uploads')  # Cria o diretório de uploads se não existir
    with app.app_context():
        reset_database()  # Limpar o banco de dados antes de iniciar a aplicação
    app.run(debug=True)
