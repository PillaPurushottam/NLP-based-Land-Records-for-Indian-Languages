
from flask import Flask,render_template,request
app=Flask(__name__)
@app.route("/",methods=["GET","POST"])
def home():
    res=None
    if request.method=="POST":
        res="Model loaded after training"
    return render_template("index.html",res=res)
app.run()
