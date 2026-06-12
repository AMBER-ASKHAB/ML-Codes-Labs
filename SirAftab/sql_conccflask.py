from flask import Flask, request, jsonify
import pyodbc
import os
import time

app = Flask(__name__)

# ---------------- BASE PATH ----------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ---------------- UPLOAD FOLDER ----------------
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ---------------- DB CONNECTION ----------------
try:
    conn = pyodbc.connect(
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=DESKTOP-DESKPUC;"
        "DATABASE=pai;"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )
    cursor = conn.cursor()
    print("✅ SQL Server Connected Successfully!")

except Exception as e:
    print("❌ Connection Failed:")
    print(e)
# =========================================================
# ADD MOBILE
# =========================================================
@app.route("/mobiles", methods=["POST"])
def add_mobile():

    model = request.form.get("model")
    price = request.form.get("price")
    cover = request.files.get("cover")
    profile=request.files.get("profilepic")

    # -------- VALIDATION --------
    if not model or not price:
        return jsonify({"error": "Model and Price are required"}), 400

    # -------- SAVE COVER IMAGE --------
    cover_path = None
    if cover and cover.filename != "":
        cover_name = str(int(time.time())) + "_" + cover.filename
        cover_path = os.path.join(UPLOAD_FOLDER, cover_name)
        cover.save(cover_path)

    # -------- INSERT INTO DB --------
    cursor.execute("""
        INSERT INTO Mobile (Model, Price, CoverImage)
        VALUES (?, ?, ?)
    """, model, float(price), cover_path)

    conn.commit()

    return jsonify({"message": "Mobile added successfully"})


# =========================================================
# GET ALL MOBILES
# =========================================================
@app.route("/mobiles", methods=["GET"])
def get_mobiles():

    cursor.execute("SELECT * FROM Mobile")
    rows = cursor.fetchall()

    result = []

    for m in rows:
        result.append({
            "id": m.Id,
            "model": m.Model,
            "price": float(m.Price),
            "cover_image": m.CoverImage
        })

    return jsonify(result)


# =========================================================
# UPDATE MOBILE
# =========================================================
@app.route("/mobiles/<int:id>", methods=["PUT"])
def update_mobile(id):

    model = request.form.get("model")
    price = request.form.get("price")

    if not model or not price:
        return jsonify({"error": "Model and Price required"}), 400

    cursor.execute("""
        UPDATE Mobile
        SET Model=?, Price=?
        WHERE Id=?
    """, model, float(price), id)

    conn.commit()

    return jsonify({"message": "Mobile updated successfully"})


# =========================================================
# DELETE MOBILE
# =========================================================
@app.route("/mobiles/<int:id>", methods=["DELETE"])
def delete_mobile(id):

    cursor.execute("SELECT CoverImage FROM Mobile WHERE Id=?", id)
    mobile = cursor.fetchone()

    # delete file
    if mobile and mobile.CoverImage and os.path.exists(mobile.CoverImage):
        os.remove(mobile.CoverImage)

    # delete record
    cursor.execute("DELETE FROM Mobile WHERE Id=?", id)
    conn.commit()

    return jsonify({"message": "Mobile deleted successfully"})


# =========================================================
# RUN APP
# =========================================================
if __name__ == "__main__":
    app.run(debug=True)