from flask import Flask, request, jsonify
from pymongo import MongoClient
import bcrypt
import razorpay

app = Flask(__name__)

# MongoDB
client = MongoClient("mongodb+srv://admin:admin123@cluster0.hjwshjq.mongodb.net/?appName=Cluster0")
db = client['edtech']
users = db['users']

# Razorpay
rzp = razorpay.Client(auth=("rzp_test_SvdtBGM7FdBcyL", "hVKs2yf27crrBm1EzpNOe8Shj"))

@app.route('/')
def home():
    return "Server chal raha hai! ✅"

@app.route('/signup', methods=['POST'])
def signup():
    data = request.get_json()
    name = data['name']
    email = data['email']
    password = data['password'].encode('utf-8')
    hashed = bcrypt.hashpw(password, bcrypt.gensalt())
    users.insert_one({"name": name, "email": email, "password": hashed})
    return jsonify({"message": "Signup successful!"}), 201

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data['email']
    password = data['password'].encode('utf-8')
    user = users.find_one({"email": email})
    if user and bcrypt.checkpw(password, user['password']):
        return jsonify({"message": "Login successful!"}), 200
    return jsonify({"message": "Invalid credentials!"}), 401

@app.route('/payment', methods=['POST'])
def payment():
    data = request.get_json()
    amount = data['amount']
    order = rzp.order.create({
        "amount": amount * 100,
        "currency": "INR",
        "payment_capture": 1
    })
    return jsonify({"order_id": order['id'], "amount": amount}), 200

if __name__ == '__main__':
    app.run(debug=True)