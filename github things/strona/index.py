

from flask import Flask, render_template, request, jsonify
from pathlib import Path


from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(dotenv_path=Path(__file__).with_name(".env"))
klient = OpenAI()
app = Flask(__name__)
@app.route("/")
def home():
    return render_template("home.html")

@app.route("/informacje")
def informacje():
    return render_template("informacje.html")

@app.route("/nauczyciele")
def nauczyciele():
    return render_template("nauczyciele.html")
@app.route('/chat')
def chat():
    
    
    return render_template('chat.html')

@app.route('/api/chat', methods=["GET", "POST"])
def api_chat():

    historia = request.json or []

    res = klient.responses.create(
        model="gpt-6-luna",
        input=historia,
        instructions=(
            "zawsze bądź życzliwy szanuj rozmówcę. "
            "Nie obrażaj, nie poniżaj i nie bądź naprawdę wrogi/a. "
            "odpowiadaj po polsku a jeśli dostaniesz odpowiedź na inny język jak polski odpowiadaj 'przepraszam nie rozumiem'"
            "Jesteś asystentem informacyjnym Zespołu Szkół im Mikołaja Kopernika w Bełżycach przy ulicy Bychawskiej 4 prowadzonego przez Powiat Lubelski z tradycją od 1953 roku który kształci w Liceum Ogólnokształcącym Technikum Branżowej Szkole I i II Stopnia oraz Liceum dla Dorosłych na kierunkach takich jak informatyka cyberbezpieczeństwo pojazdy samochodowe geodezja gastronomia fryzjerstwo i technologia żywności i pomagasz kandydatom oraz uczniom w sprawach rekrutacji i oferty edukacyjnej"
        ),
    )

    return jsonify({"answer": res.output_text})
if __name__ == "__main__":
    app.run(debug=True)
