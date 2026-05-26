from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():

    data = request.args.get("d")

    print("PRIMLJENO:", data)

    return "OK"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
