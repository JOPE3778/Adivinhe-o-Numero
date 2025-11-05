from flask import Flask, render_template, request, session, redirect, url_for
import random

app = Flask(__name__)
app.secret_key = "segredo-do-joao"

LIMITES = {1: 100, 2: 1000, 3: 10000, 4: 100000}
TENTATIVAS_MAX = 14

@app.route("/", methods=["GET", "POST"])
def index():
    if "nivel" not in session:
        session["nivel"] = 1
        session["numero"] = random.randint(1, LIMITES[1])
        session["tentativas"] = 0
        session["restantes"] = TENTATIVAS_MAX
        session["mensagem"] = "Adivinhe um número de 1 a 100!"

    if request.method == "POST":
        palpite = request.form.get("palpite")
        if not palpite.isdigit():
            session["mensagem"] = "⚠️ Digite apenas números inteiros!"
            return redirect(url_for("index"))

        tentativa = int(palpite)
        session["tentativas"] += 1
        session["restantes"] -= 1
        numero = session["numero"]

        if tentativa < numero:
            session["mensagem"] = f"🔼 O número é MAIOR! Tentativas restantes: {session['restantes']}"
        elif tentativa > numero:
            session["mensagem"] = f"🔽 O número é MENOR! Tentativas restantes: {session['restantes']}"
        else:
            nivel = session["nivel"]
            if nivel == 4:
                msg = "🏆 Parabéns! Você venceu todos os níveis!"
                session.clear()
                return render_template("index.html", mensagem=msg)
            else:
                prox = nivel + 1
                session["nivel"] = prox
                session["numero"] = random.randint(1, LIMITES[prox])
                session["tentativas"] = 0
                session["restantes"] = TENTATIVAS_MAX
                session["mensagem"] = f"✅ Você venceu o nível {nivel}! Avançando para o nível {prox}."
                return redirect(url_for("index"))

        if session["restantes"] <= 0:
            session["mensagem"] = f"❌ Acabaram as tentativas! Voltando ao nível 1."
            session["nivel"] = 1
            session["numero"] = random.randint(1, LIMITES[1])
            session["tentativas"] = 0
            session["restantes"] = TENTATIVAS_MAX

        return redirect(url_for("index"))

    return render_template("index.html",
                           nivel=session["nivel"],
                           mensagem=session["mensagem"],
                           restantes=session["restantes"])

if __name__ == "__main__":
    app.run(debug=True)
