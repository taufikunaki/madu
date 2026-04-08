from flask import Flask, render_template, request, jsonify
import nltk
from nltk.tokenize import word_tokenize

app = Flask(__name__)

# Data produk
products = [
    {
        "nama": "Madu Hutan",
        "harga": "Rp100.000",
        "gambar": "madu.jpg"
    },
    {
        "nama": "Madu Herbal",
        "harga": "Rp120.000",
        "gambar": "madu.jpg"
    }
]

@app.route("/")
def home():
    return render_template("index.html", products=products)

# NLP sederhana
def chatbot_response(text):
    text = text.lower()

    if "harga" in text:
        return "Harga madu mulai dari Rp100.000 sampai Rp120.000"
    
    elif "manfaat" in text:
        return "Madu bermanfaat untuk daya tahan tubuh"
    
    elif "order" in text or "beli" in text:
        return "Silakan order via WhatsApp: 08xxxx"
    
    elif "lokasi" in text:
        return "Kami berada di Yogyakarta"
    
    elif "jual" in text:
        return "Kami menjual berbagai macam madu"
    
    elif "kirim" in text:
        return "Kami akan mengirim madu menggunakan layanan Jasa Kirim JNT dan JNE"
    
    elif "ngirim" in text:
        return "Kami akan mengirim madu menggunakan layanan Jasa Kirim JNT dan JNE"
    
    elif "halo" in text or "hai" in text:
        return "Halo! Ada yang bisa saya bantu?"
    
    else:
        return "Maaf, saya belum paham 😊"

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json["message"]
    print("User:", user_input)  # DEBUG

    response = chatbot_response(user_input)
    print("Bot:", response)    # DEBUG

    return jsonify({"reply": response})

if __name__ == "__main__":
    app.run(debug=True)