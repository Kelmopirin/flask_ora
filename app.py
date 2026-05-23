from flask import Flask,render_template,request,redirect
import random

#GET, POST, PUT, DELETE
app=Flask("Helloworld")
shorts={}
@app.get("/")
def home():
    return render_template("index.html")
@app.post("/submit")
def submit():
    alias=request.form.get("alias")
    url=request.form.get("url")
    if alias in shorts:
        return "Ez az alial már létezik", 403
    else:
        shorts[alias]=url
        return shorts
@app.get("/<alias>")
def retirect_to_valami(alias):
    if alias in shorts:
        return redirect(shorts[alias])
    else:
        return "Ez nem létezik!",404
    
app.run(debug=True,host="0.0.0.0")