"""
الخادم الرئيسي — Flask API
نظام ذاتي بالكامل — كل شيء يعمل محلياً على الجهاز
"""
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import config

app = Flask(__name__, static_folder="ui", static_url_path="")
CORS(app)

# ========== تهيئة المحركات ==========
print("=" * 50)
print(">>> Starting Aya AI System...")
print("    Self-contained -- No external API")
print("=" * 50)

from llm_engine import LLMEngine
from rag_engine import RAGEngine
from reasoning_engine import ReasoningEngine

llm = LLMEngine()
rag = RAGEngine()
brain = ReasoningEngine(llm, rag)
print("\n[OK] All engines ready!")
print(f">>> Open browser at: http://localhost:{config.PORT}")
print("=" * 50)


@app.route("/")
def serve_ui():
    return send_from_directory("ui", "index.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    """نقطة نهاية المحادثة الرئيسية"""
    data = request.get_json()
    user_message = data.get("message", "").strip()

    if not user_message:
        return jsonify({"error": "الرسالة فارغة"}), 400

    # استخدام المراجعة الذاتية للأسئلة الطويلة والمهمة
    use_reflection = len(user_message) > 20
    result = brain.think_and_respond(user_message, use_reflection=use_reflection)

    return jsonify({
        "answer": result["answer"],
        "rag_used": bool(result["rag_context"]),
        "reflection_used": result["had_reflection"],
    })


@app.route("/api/clear", methods=["POST"])
def clear():
    """مسح سجل المحادثة"""
    brain.clear_history()
    return jsonify({"status": "تم مسح المحادثة"})


@app.route("/api/status", methods=["GET"])
def status():
    """حالة النظام"""
    stats = rag.get_stats()
    return jsonify({
        "status": "online",
        "model": config.LOCAL_MODEL,
        "knowledge_chunks": stats["total_chunks"],
        "mode": "محلي — بدون API" if not config.USE_GEMINI else "Gemini API",
    })


@app.route("/api/suggestions", methods=["GET"])
def suggestions():
    """اقتراحات أسئلة"""
    return jsonify({
        "suggestions": config.SUGGESTED_QUESTIONS
    })


if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    os.makedirs("knowledge", exist_ok=True)
    os.makedirs("ui", exist_ok=True)
    app.run(host=config.HOST, port=config.PORT, debug=False)
