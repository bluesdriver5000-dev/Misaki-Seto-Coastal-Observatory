from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello():
    return "Misaki Observatory is alive."

if __name__ == "__main__":
    app.run()
