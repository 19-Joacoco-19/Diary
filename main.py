from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///diary.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Tarea #1. Creando la tabla de la DB
class Card(db.Model):
    # El Id de la entrada
    id = db.Column(db.Integer, primary_key=True)
    # El título de la entrada
    title = db.Column(db.String(100), nullable=False)
    # El subtítulo de la entrada
    subtitle = db.Column(db.String(300), nullable=False)
    # El texto de la entrada
    text = db.Column(db.Text, nullable=False)

    
    def __repr__(self):
        return f'<Card {self.id}>'

@app.route('/')
def index():
    # Tarea #2. Mostrando los objetos de la BD en index.html
    cards = Card.query.order_by(Card.id).all()
    
    return render_template('index.html', cards=cards)

@app.route('/card/<int:id>')
def card(id):
    # Tarea #2. Mostrando la tarjeta correcta por su id
    card = Card.query.get(id)

    return render_template('card.html', card=card)

@app.route('/create')
def create():
    return render_template('create_card.html')

@app.route('/form_create', methods=['GET','POST'])
def form_create():
    if request.method == 'POST':
        # Obteniendo los datos del formulario
        title =  request.form['title']
        subtitle =  request.form['subtitle']
        text =  request.form['text']

        # Tarea #2. Crear una forma de almacenar datos en la BD
        card = Card(title=title, subtitle=subtitle, text=text)

        db.session.add(card)

        db.session.commit()
        
        return redirect('/')

if __name__ == "__main__":
    app.run(debug=True)