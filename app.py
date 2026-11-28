from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Welcome to My New Buses</h1>
    <h2>Available Buses</h2>
    <p>1. Orange Travels - Hyderabad to Bangalore</p>
    <p>2. Morning Star - Hyderabad to Chennai</p>
    <p>3. New Buses Express - Hyderabad to Vijayawada</p>
    <h2>Happy Journey!</h2>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
