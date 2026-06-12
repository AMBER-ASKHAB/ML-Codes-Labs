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

# ---------------- ALLOWED IMAGE TYPES ----------------
ALLOWED_EXTENSIONS = ["jpg", "jpeg", "png"]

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
    print("SQL Server Connected Successfully!")

except Exception as e:
    print("Connection Failed:")
    print(e)


# =========================================================
# CHECK IMAGE FORMAT
# =========================================================
def allowed_file(filename):
    ext = filename.split(".")[-1].lower()
    return ext in ALLOWED_EXTENSIONS


# =========================================================
# ADD MOBILE
# =========================================================
@app.route("/mobiles", methods=["POST"])
def add_mobile():

    model = request.form.get("model")
    price = request.form.get("price")
    cover = request.files.get("cover")
    additional_files = request.files.getlist("additional_images")

    # -------- VALIDATION --------
    if not model or not price:
        return jsonify({"error": "Model and Price are required"}), 400

    try:
        price = float(price)
    except:
        return jsonify({"error": "Price must be numeric"}), 400

    # -------- SAVE COVER IMAGE --------
    cover_path = None

    if cover and cover.filename != "":
        if not allowed_file(cover.filename):
            return jsonify({"error": "Cover image must be JPG or PNG"}), 400

        cover_name = str(int(time.time())) + "_" + cover.filename
        cover_path = os.path.join(UPLOAD_FOLDER, cover_name)
        cover.save(cover_path)

    # -------- SAVE ADDITIONAL IMAGES --------
    additional_paths = []

    for file in additional_files:
        if file and file.filename != "":
            if not allowed_file(file.filename):
                continue

            file_name = str(int(time.time())) + "_" + file.filename
            file_path = os.path.join(UPLOAD_FOLDER, file_name)
            file.save(file_path)

            additional_paths.append(file_path)

    additional_images = ",".join(additional_paths)

    # -------- INSERT INTO DB --------
    cursor.execute("""
        INSERT INTO Mobile (Model, Price, CoverImage, AdditionalImages)
        VALUES (?, ?, ?, ?)
    """, model, price, cover_path, additional_images)

    conn.commit()

    return jsonify({
        "message": "Mobile added successfully"
    }), 201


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
            "cover_image": m.CoverImage,
            "additional_images": m.AdditionalImages.split(",") if m.AdditionalImages else []
        })

    return jsonify(result), 200


# =========================================================
# GET SINGLE MOBILE
# =========================================================
@app.route("/mobiles/<int:id>", methods=["GET"])
def get_single_mobile(id):

    cursor.execute("SELECT * FROM Mobile WHERE Id=?", id)
    m = cursor.fetchone()

    if not m:
        return jsonify({"error": "Mobile not found"}), 404

    result = {
        "id": m.Id,
        "model": m.Model,
        "price": float(m.Price),
        "cover_image": m.CoverImage,
        "additional_images": m.AdditionalImages.split(",") if m.AdditionalImages else []
    }

    return jsonify(result), 200


# =========================================================
# UPDATE MOBILE
# =========================================================
@app.route("/mobiles/<int:id>", methods=["PUT"])
def update_mobile(id):

    model = request.form.get("model")
    price = request.form.get("price")
    cover = request.files.get("cover")
    additional_files = request.files.getlist("additional_images")

    # -------- VALIDATION --------
    if not model or not price:
        return jsonify({"error": "Model and Price are required"}), 400

    try:
        price = float(price)
    except:
        return jsonify({"error": "Price must be numeric"}), 400

    # -------- GET OLD RECORD --------
    cursor.execute("SELECT * FROM Mobile WHERE Id=?", id)
    old_mobile = cursor.fetchone()

    if not old_mobile:
        return jsonify({"error": "Mobile not found"}), 404

    cover_path = old_mobile.CoverImage
    additional_paths = old_mobile.AdditionalImages.split(",") if old_mobile.AdditionalImages else []

    # -------- UPDATE COVER IMAGE --------
    if cover and cover.filename != "":
        if not allowed_file(cover.filename):
            return jsonify({"error": "Cover image must be JPG or PNG"}), 400

        # Delete old cover
        if cover_path and os.path.exists(cover_path):
            os.remove(cover_path)

        # Save new cover
        cover_name = str(int(time.time())) + "_" + cover.filename
        cover_path = os.path.join(UPLOAD_FOLDER, cover_name)
        cover.save(cover_path)

    # -------- UPDATE ADDITIONAL IMAGES --------
    if additional_files:

        # Delete old additional images
        for img in additional_paths:
            if img and os.path.exists(img):
                os.remove(img)

        additional_paths = []

        for file in additional_files:
            if file and file.filename != "":
                if not allowed_file(file.filename):
                    continue

                file_name = str(int(time.time())) + "_" + file.filename
                file_path = os.path.join(UPLOAD_FOLDER, file_name)
                file.save(file_path)

                additional_paths.append(file_path)

    additional_images = ",".join(additional_paths)

    # -------- UPDATE DATABASE --------
    cursor.execute("""
        UPDATE Mobile
        SET Model=?, Price=?, CoverImage=?, AdditionalImages=?
        WHERE Id=?
    """, model, price, cover_path, additional_images, id)

    conn.commit()

    return jsonify({
        "message": "Mobile updated successfully"
    }), 200


# =========================================================
# DELETE MOBILE
# =========================================================
@app.route("/mobiles/<int:id>", methods=["DELETE"])
def delete_mobile(id):

    # -------- GET RECORD --------
    cursor.execute("SELECT * FROM Mobile WHERE Id=?", id)
    mobile = cursor.fetchone()

    if not mobile:
        return jsonify({"error": "Mobile not found"}), 404

    # -------- DELETE COVER IMAGE --------
    if mobile.CoverImage and os.path.exists(mobile.CoverImage):
        os.remove(mobile.CoverImage)

    # -------- DELETE ADDITIONAL IMAGES --------
    if mobile.AdditionalImages:
        for img in mobile.AdditionalImages.split(","):
            if img and os.path.exists(img):
                os.remove(img)

    # -------- DELETE DATABASE RECORD --------
    cursor.execute("DELETE FROM Mobile WHERE Id=?", id)
    conn.commit()

    return jsonify({
        "message": "Mobile deleted successfully"
    }), 200


# =========================================================
# RUN APP
# =========================================================
if __name__ == "__main__":
    app.run(debug=True)