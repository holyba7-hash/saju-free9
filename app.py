
from flask import Flask, render_template, request
import requests

app = Flask(__name__)

PROXY_API_URL = "https://proxy-saju.example.com/api"  # 예시 프록시 API 주소
TEST_KEY = "proxy_test_key_1234"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/result", methods=["POST"])
def result():
    name = request.form["name"]
    gender = request.form["gender"]
    birthdate = request.form["birthdate"]
    birthtime = request.form["birthtime"]
    
    payload = {
        "name": name,
        "gender": gender,
        "birthdate": birthdate,
        "birthtime": birthtime,
        "key": TEST_KEY
    }
    try:
        res = requests.post(PROXY_API_URL, json=payload, timeout=5)
        data = res.json()
        # 생활언어 해석
        interpretation = f"""<h2>{name}님의 운세</h2>
        <p><b>경제:</b> {data.get('economy','올해는 재정적으로 안정 또는 성장이 기대됩니다.')}</p>
        <p><b>대인관계:</b> {data.get('relationship','사람들과의 관계에서 기회가 열릴 시기입니다.')}</p>
        <p><b>건강:</b> {data.get('health','건강관리에 신경써야 할 때입니다.')}</p>
        """
    except Exception as e:
        interpretation = f"<p>API 호출 중 오류 발생: {e}</p>"
    
    return interpretation

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
