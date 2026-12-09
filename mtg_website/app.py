from .scryfall import get_card
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    card = None
    searched = False

    if request.method == 'POST':
        card_name = request.form.get('card_name')
        if card_name:
            card = get_card(card_name)
            searched = True

    return render_template('index.html', card= card, searched= searched)

if __name__ == '__main__':
    app.run(debug=True)