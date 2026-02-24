from flask import Flask, render_template, request #ni istokot requests!
import random 
app = Flask(__name__)

@app.route("/") #prva stran
def hello_world():
    return render_template ("index.html")

@app.route("/coinFlip") #route ki kliče html kodo za vizualnoprikazovanje
def coinFlip():
    return render_template ("coinFlip.html")

@app.route("/coinData") #del ki kliče logični del(java scripta)
def coinData():
    #print(request.form) v primeru POST
    print(request.args)
    rnd=random.randint(0,1)
    status=["HEADS", "TAILS"][rnd]
    # Določitev URL-ja za sliko glede na stanje
    if status == "HEADS":
        img_url = "https://i.postimg.cc/CBNJNfDJ/head.png"
    else:
        img_url = "https://i.postimg.cc/zysdXN8w/tail.png"

    # Pošlji JSON z url in statusom
    return {"img": img_url, "status": status}




app.run(debug=True)