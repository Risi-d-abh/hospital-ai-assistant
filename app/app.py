from ai import ask_ai
from flask import Flask, render_template, request
from database import init_db, save_chat,get_chats

app = Flask(
    __name__,
    template_folder="../templates",
    static_folder="../static"
)

init_db()

@app.route("/", methods=["GET", "POST"])
def home():

    result = ""

    if request.method == "POST":

        symptoms = request.form["symptoms"]

        result = ask_ai(symptoms)
        
        save_chat(symptoms, result)
        chats = get_chats()

    return render_template(
        "index.html",
        result=result,
        chats=chats
    )

if __name__ == "__main__":
    app.run(debug=True)
    
