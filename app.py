from flask import Flask, render_template, request, redirect, url_for, session
import random, csv, os

app = Flask(__name__)
app.secret_key = "phep_cong_bi_mat_2025"

def dinh_dang_so(n):
    return f"({n})" if n < 0 else str(n)

def ghi_csv(hoc_sinh, cau_hoi, tra_loi, ket_qua, dap_an):
    file_moi = not os.path.exists("ket_qua.csv")
    with open("ket_qua.csv", mode="a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if file_moi:
            writer.writerow(["Tên học sinh", "Câu hỏi", "HS trả lời", "Kết quả", "Đáp án đúng"])
        writer.writerow([hoc_sinh, cau_hoi, tra_loi, ket_qua, dap_an])

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        ten = request.form["ten"].strip()
        if not ten:
            return render_template("home.html", error="⚠️ Vui lòng nhập tên học sinh!")
        session["hoc_sinh"] = ten
        session["tong"] = 0
        session["dung"] = 0
        return redirect(url_for("bai_toan"))
    return render_template("home.html")

@app.route("/bai", methods=["GET", "POST"])
def bai_toan():
    if "hoc_sinh" not in session:
        return redirect(url_for("home"))

    if request.method == "POST":
        dapan = request.form.get("dapan","").strip()
        so1, so2 = session["so1"], session["so2"]
        try:
            dapan_int = int(dapan)
            session["tong"] += 1
            if dapan_int == so1 + so2:
                session["dung"] += 1
                ket_qua = "Đúng"
                thong_bao = "🎉 Đúng rồi!"
                am_thanh = "dung"
            else:
                ket_qua = "Sai"
                thong_bao = f"❌ Sai, đáp án đúng là {so1 + so2}"
                am_thanh = "sai"
            cau_hoi_text = f"{dinh_dang_so(so1)} + {dinh_dang_so(so2)}"
            ghi_csv(session["hoc_sinh"], cau_hoi_text, dapan, ket_qua, so1 + so2)
        except Exception:
            thong_bao = "⚠️ Vui lòng nhập số hợp lệ!"
            am_thanh = "loi"
        return render_template("bai.html",
                               cau_hoi=f"{dinh_dang_so(session['so1'])} + {dinh_dang_so(session['so2'])} = ?",
                               thong_bao=thong_bao,
                               am_thanh=am_thanh,
                               tong=session["tong"],
                               dung=session["dung"])

    session["so1"] = random.randint(-20, 20)
    session["so2"] = random.randint(-20, 20)
    return render_template("bai.html",
                           cau_hoi=f"{dinh_dang_so(session['so1'])} + {dinh_dang_so(session['so2'])} = ?",
                           thong_bao="",
                           am_thanh="",
                           tong=session["tong"],
                           dung=session["dung"])

@app.route("/thongke")
def thong_ke():
    tong = session.get("tong", 0)
    dung = session.get("dung", 0)
    sai = tong - dung
    ti_le = (dung / tong * 100) if tong > 0 else 0

    ghi_csv(session["hoc_sinh"], "Tổng kết", f"Đúng {dung}/Sai {sai}", f"Tỉ lệ {ti_le:.1f}%", "-")

    return render_template("thongke.html",
                           ten=session["hoc_sinh"],
                           tong=tong,
                           dung=dung,
                           sai=sai,
                           ti_le=ti_le)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
