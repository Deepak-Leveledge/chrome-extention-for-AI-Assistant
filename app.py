from flask import Flask, request, jsonify
import requests
from flask_cors import CORS

app = Flask(__name__)
CORS(app)



# Add a root route
@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Gemini API server is running"})


@app.route("/ask-gemini", methods=["POST"])
def ask_gemini():
    data = request.json
    prompt = data.get("prompt")
    api_key = data.get("api_key")

    if not prompt or not api_key:
        return jsonify({"error": "Prompt and API key required"}), 400

    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}"
    payload = {
        "contents": [{"parts": [{"text": prompt}]}]
    }
   


    try:
        response = requests.post(url, json=payload)
        print("Status Code:", response.status_code)
        print("Raw Response:", response.text)
        
        if response.status_code != 200:
            return jsonify({"error": f"API Error: {response.text}"}), response.status_code
            
        result = response.json()
        if not result.get("candidates"):
            return jsonify({"error": "No response from Gemini API"}), 500
            
        output = result.get("candidates", [{}])[0].get("content", {}).get("parts", [{}])[0].get("text", "No response")
        
        return jsonify({"response": output})
    except Exception as e:
        # print("Error:", str(e))
        return jsonify({"error": str(e)}), 500
    
    


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
