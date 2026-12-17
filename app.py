# Importation de Flask et de ses outils
# request : lit les données envoyées par un formulaire
# redirect / url_for : renvoient le navigateur vers une autre route
from flask import Flask, render_template, request, redirect, url_for
import json  # module pour convertir des données Python en texte JSON

# Création de l'application
app = Flask(__name__)

# Liste de dictionnaires demandée par l'énoncé
persons = [
    {"nom": "nom1", "prenom": "prenom1", "points": 5},
    {"nom": "nom2", "prenom": "prenom2", "points": 10},
    {"nom": "nom3", "prenom": "prenom3", "points": 15},
]

# Fonction utilitaire : calcule le nombre de lignes et le total des points
def calculer_resume():
    lignes = len(persons)                         # nombre de personnes
    points = sum(p["points"] for p in persons)    # total des points
    return lignes, points

# ---------- Route / : page d'accueil ----------
@app.route("/")
def index():
    lignes, points = calculer_resume()
    return render_template("index.html", persons=persons, lignes=lignes, points=points)

# ---------- Route /formAdd : affiche le formulaire d'ajout ----------
@app.route("/formAdd")
def formAdd():
    return render_template("formAdd.html")

# ---------- Route /addPerson : reçoit le formulaire (méthode POST) ----------
@app.route("/addPerson", methods=["POST"])
def addPerson():
    # request.form lit les champs grâce à leur attribut name
    nom = request.form["nom"]
    prenom = request.form["prenom"]
    try:
        points = int(request.form["points"])  # convertit le texte en nombre entier
    except ValueError:
        # Si ce n'est pas un nombre, on revient au formulaire
        return redirect(url_for("formAdd"))
    # Ajout du nouveau dictionnaire à la fin de la liste
    persons.append({"nom": nom, "prenom": prenom, "points": points})
    # Retour à la page d'accueil
    return redirect(url_for("index"))

# ---------- Route /formDelete : affiche le formulaire de suppression ----------
@app.route("/formDelete")
def formDelete():
    return render_template("formDelete.html")

# ---------- Route /deletePerson : supprime la ligne dont le N° est saisi ----------
@app.route("/deletePerson", methods=["POST"])
def deletePerson():
    try:
        numero = int(request.form["id"])      # N° saisi par l'utilisateur
    except ValueError:
        return redirect(url_for("formDelete"))
    # Le N° affiché commence à 1, mais les indices de liste commencent à 0
    if 1 <= numero <= len(persons):
        persons.pop(numero - 1)               # supprime l'élément à cette position
    return redirect(url_for("index"))

# ---------- Route /dataJson : affiche persons, lignes, points en JSON ----------
@app.route("/dataJson")
def dataJson():
    lignes, points = calculer_resume()
    # Dictionnaire qui regroupe les 3 variables : data, lignes et points
    donnees = {"data": persons, "lignes": lignes, "points": points}
    # json.dumps transforme le dictionnaire en texte JSON
    texte_json = json.dumps(donnees, ensure_ascii=False)
    # Affiche aussi le JSON dans la console (terminal) du serveur
    print(texte_json)
    return render_template("dataJson.html", texte_json=texte_json)

# Lancement du serveur
if __name__ == "__main__":
    app.run(debug=True)