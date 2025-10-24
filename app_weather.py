from flask import Flask, request, render_template_string

app = Flask(__name__)

# Giả lập dữ liệu thời tiết (bạn có thể mở rộng sau này)
WEATHER_DATA = {
    "hanoi": {"temp": 30, "desc": "☀️ Nắng nhẹ"},
    "danang": {"temp": 28, "desc": "🌤 Có mây"},
    "hcm": {"temp": 32, "desc": "🌞 Nắng nóng"},
    "london": {"temp": 16, "desc": "🌧 Mưa nhẹ"},
    "tokyo": {"temp": 22, "desc": "⛅ Ít mây"}
}

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>🌦 Weather App</title>
    <style>
        body { font-family: Arial; background: #f1f1f1; text-align: center; padding: 50px; }
        .box { background: white; padding: 30px; border-radius: 10px; display: inline-block; }
        input, button { padding: 10px; font-size: 16px; margin: 5px; }
    </style>
</head>
<body>
    <div class="box">
        <h1>🌦 Weather App</h1>
        <form method="POST">
            <input type="text" name="city" placeholder="Nhập tên thành phố (VD: hanoi)" required>
            <button type="submit">Tìm kiếm</button>
        </form>

        {% if weather %}
            <h2>Kết quả cho {{ city|capitalize }}</h2>
            <p>Nhiệt độ: {{ weather.temp }}°C</p>
            <p>Thời tiết: {{ weather.desc }}</p>
        {% elif city %}
            <p>❌ Không có dữ liệu cho thành phố '{{ city }}'</p>
        {% endif %}
    </div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    city = None
    weather = None
    if request.method == "POST":
        city = request.form["city"].strip().lower()
        weather = WEATHER_DATA.get(city)
    return render_template_string(HTML_TEMPLATE, city=city, weather=weather)

if __name__ == "__main__":
    app.run(debug=True)
