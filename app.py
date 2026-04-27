from flask import Flask, render_template, request, jsonify
import json, os
from datetime import datetime, timedelta
from collections import defaultdict

app = Flask(__name__)
DATA_FILE = "stock_data.json"

PRODUCTS = [
    {"id": 1,  "name": "Máscaras N95",            "category": "EPIs",           "unit": "un", "price": 0.85, "min_stock": 50},
    {"id": 2,  "name": "Máscaras cirúrgicas",      "category": "EPIs",           "unit": "cx", "price": 4.50, "min_stock": 10},
    {"id": 3,  "name": "Batas descartáveis",       "category": "EPIs",           "unit": "un", "price": 1.20, "min_stock": 30},
    {"id": 4,  "name": "Luvas descartáveis",       "category": "EPIs",           "unit": "cx", "price": 5.00, "min_stock": 10},
    {"id": 5,  "name": "Óculos de proteção",       "category": "EPIs",           "unit": "un", "price": 2.50, "min_stock": 10},
    {"id": 6,  "name": "Pezinhos descartáveis",    "category": "EPIs",           "unit": "cx", "price": 3.00, "min_stock": 5},
    {"id": 7,  "name": "Kit primeiros socorros",   "category": "Emergência",     "unit": "un", "price": 25.00,"min_stock": 2},
    {"id": 8,  "name": "Ligaduras",                "category": "Emergência",     "unit": "un", "price": 0.80, "min_stock": 20},
    {"id": 9,  "name": "Compressas",               "category": "Emergência",     "unit": "cx", "price": 3.50, "min_stock": 10},
    {"id": 10, "name": "Álcool antisséptico",      "category": "Emergência",     "unit": "L",  "price": 3.20, "min_stock": 5},
    {"id": 11, "name": "Solução iodada",           "category": "Emergência",     "unit": "un", "price": 2.80, "min_stock": 5},
    {"id": 12, "name": "Paracetamol",              "category": "Emergência",     "unit": "cx", "price": 4.00, "min_stock": 3},
    {"id": 13, "name": "Anti-inflamatório",        "category": "Emergência",     "unit": "cx", "price": 5.50, "min_stock": 3},
    {"id": 14, "name": "Pilhas AA",                "category": "Avaliação",      "unit": "cx", "price": 3.00, "min_stock": 5},
    {"id": 15, "name": "Pilhas AAA",               "category": "Avaliação",      "unit": "cx", "price": 3.00, "min_stock": 5},
    {"id": 16, "name": "Algodão",                  "category": "Exames",         "unit": "cx", "price": 2.50, "min_stock": 10},
    {"id": 17, "name": "Lancetas",                 "category": "Exames",         "unit": "cx", "price": 6.00, "min_stock": 5},
    {"id": 18, "name": "Copos de urina",           "category": "Exames",         "unit": "cx", "price": 4.00, "min_stock": 5},
    {"id": 19, "name": "Tiras colesterol",         "category": "Exames",         "unit": "cx", "price": 18.00,"min_stock": 3},
    {"id": 20, "name": "Tiras glicémia",           "category": "Exames",         "unit": "cx", "price": 15.00,"min_stock": 3},
    {"id": 21, "name": "Tiras urina tipo II",      "category": "Exames",         "unit": "cx", "price": 12.00,"min_stock": 3},
    {"id": 22, "name": "Pensos rápidos",           "category": "Exames",         "unit": "cx", "price": 3.50, "min_stock": 5},
    {"id": 23, "name": "Rolo ECG Cardioline",      "category": "Exames",         "unit": "un", "price": 4.50, "min_stock": 5},
    {"id": 24, "name": "Rolo ECG BTL",             "category": "Exames",         "unit": "un", "price": 4.50, "min_stock": 5},
    {"id": 25, "name": "Rolo de marquesa",         "category": "Exames",         "unit": "un", "price": 6.00, "min_stock": 3},
    {"id": 26, "name": "Testes de álcool",         "category": "Outros Exames",  "unit": "cx", "price": 22.00,"min_stock": 3},
    {"id": 27, "name": "Testes de drogas",         "category": "Outros Exames",  "unit": "cx", "price": 30.00,"min_stock": 3},
    {"id": 28, "name": "Testes espirometria",      "category": "Outros Exames",  "unit": "cx", "price": 15.00,"min_stock": 2},
    {"id": 29, "name": "Álcool (desinfetante)",    "category": "Desinfetantes",  "unit": "L",  "price": 3.20, "min_stock": 5},
    {"id": 30, "name": "Gel para ECG",             "category": "Desinfetantes",  "unit": "un", "price": 7.00, "min_stock": 3},
    {"id": 31, "name": "Contentor perfurocortantes","category": "Suprimentos",   "unit": "un", "price": 3.50, "min_stock": 3},
    {"id": 32, "name": "Sacos lixo hospitalar",    "category": "Suprimentos",    "unit": "rl", "price": 8.00, "min_stock": 3},
    {"id": 33, "name": "Etiquetas e adesivos",     "category": "Suprimentos",    "unit": "cx", "price": 4.00, "min_stock": 2},
]

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE) as f:
            return json.load(f)
    stock = {str(p["id"]): 20 for p in PRODUCTS}
    return {"stock": stock, "movements": []}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f)

@app.route("/")
def index():
    return render_template("index.html", products=PRODUCTS)

@app.route("/api/stock")
def get_stock():
    data = load_data()
    result = []
    for p in PRODUCTS:
        qty = data["stock"].get(str(p["id"]), 0)
        result.append({**p, "quantity": qty, "low": qty <= p["min_stock"]})
    return jsonify(result)

@app.route("/api/use", methods=["POST"])
def use_products():
    body = request.json
    data = load_data()
    items = body.get("items", [])
    alerts = []
    for item in items:
        pid = str(item["product_id"])
        qty = int(item["quantity"])
        current = data["stock"].get(pid, 0)
        new_qty = max(0, current - qty)
        data["stock"][pid] = new_qty
        data["movements"].append({
            "product_id": int(pid),
            "quantity": qty,
            "date": datetime.now().isoformat(),
            "user": body.get("user", "Enfermeiro/Médico")
        })
        prod = next((p for p in PRODUCTS if str(p["id"]) == pid), None)
        if prod and new_qty <= prod["min_stock"]:
            alerts.append({"name": prod["name"], "quantity": new_qty, "min": prod["min_stock"]})
    save_data(data)
    return jsonify({"ok": True, "alerts": alerts})

@app.route("/api/movements")
def get_movements():
    data = load_data()
    return jsonify(data["movements"])

@app.route("/api/forecast")
def get_forecast():
    data = load_data()
    mvs = data["movements"]
    week_ago = (datetime.now() - timedelta(days=7)).isoformat()
    weekly = defaultdict(int)
    for m in mvs:
        if m["date"] >= week_ago:
            weekly[m["product_id"]] += m["quantity"]
    result = []
    for p in PRODUCTS:
        used = weekly.get(p["id"], 0)
        stock = data["stock"].get(str(p["id"]), 0)
        need = max(0, used - stock)
        result.append({**p, "used_week": used, "current_stock": stock,
                       "need_next_week": need, "cost": round(need * p["price"], 2)})
    return jsonify(result)

@app.route("/api/restock", methods=["POST"])
def restock():
    body = request.json
    data = load_data()
    pid = str(body["product_id"])
    qty = int(body["quantity"])
    data["stock"][pid] = data["stock"].get(pid, 0) + qty
    save_data(data)
    return jsonify({"ok": True})

if __name__ == "__main__":
    app.run(debug=True, port=5050)
