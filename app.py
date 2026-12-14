from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>My Personal Server</title>
        </head>
        <body>
            <h1>My Server is Working!</h1>
            <p>Welcome to my personal project.</p>
        </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
