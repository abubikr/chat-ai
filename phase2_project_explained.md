# 🔬 المرحلة 2: شرح المشروع ملف بملف — سطر بسطر

> [!NOTE]
> الترتيب من **الأسهل ← الأصعب**. كل ملف مشروح بالكامل.
> كل سطر عليه تعليق عربي يشرح **ماذا يفعل** و **لماذا موجود**.

---

## 📁 الملف 1: `config.py` — الإعدادات (26 سطر) ⭐

> **الهدف:** ملف مركزي يحتوي على كل إعدادات المشروع في مكان واحد.
> **الفكرة:** بدل ما تكتب الأرقام والإعدادات في كل ملف، تجمعها هنا وتستوردها.

```python
"""                                          # سطر 1: بداية Docstring (توثيق)
إعدادات مشروع آيا — الشات بوت الذكي          # سطر 2: وصف الملف
نظام ذاتي بالكامل — بدون API خارجي           # سطر 3
"""                                          # سطر 4: نهاية Docstring
                                             # سطر 5: سطر فارغ
# ======== النموذج اللغوي ========           # سطر 6: تعليق عنوان قسم
LOCAL_MODEL = "Qwen/Qwen2.5-0.5B-Instruct"  # سطر 7: اسم النموذج المحلي
#   Qwen2.5 = نموذج من شركة Alibaba
#   0.5B = 500 مليون معامل (خفيف، يشتغل على CPU)
#   Instruct = مدرب على اتباع التعليمات

GEMINI_API_KEY = ""                          # سطر 8: مفتاح Gemini API (فارغ = غير مفعل)
USE_GEMINI = False                           # سطر 9: هل نستخدم Gemini؟ لا

# ======== إعدادات RAG ========              # سطر 11
EMBEDDING_MODEL = "intfloat/multilingual-e5-small"  # سطر 12: نموذج التضمين
#   يحوّل النص لأرقام (متجهات) تمثل المعنى
#   multilingual = يدعم لغات متعددة (منها العربية)
#   small = نسخة خفيفة

FAISS_INDEX_PATH = "data/faiss_index"        # سطر 13: مكان حفظ فهرس البحث
CHUNK_SIZE = 400                             # سطر 14: حجم كل قطعة نصية (400 حرف)
CHUNK_OVERLAP = 50                           # سطر 15: تداخل بين القطع
RAG_TOP_K = 3                                # سطر 16: عدد أقرب النتائج

# ======== إعدادات التوليد ========           # سطر 18
MAX_OUTPUT_TOKENS = 512                      # سطر 19: أقصى طول للرد
TEMPERATURE = 0.7                            # سطر 20: درجة الإبداع
#   0 = حرفي ومتوقع | 1 = إبداعي جداً | 0.7 = متوازن
TOP_P = 0.9                                  # سطر 21: يختار من أعلى 90% احتمالات

# ======== إعدادات الخادم ========            # سطر 23
HOST = "0.0.0.0"                             # سطر 24: يستمع على كل العناوين
PORT = 5000                                  # سطر 25: رقم المنفذ
```

### 🎯 أسئلة متوقعة على هذا الملف:

| السؤال | الإجابة |
|--------|---------|
| ليش ملف config منفصل؟ | لتسهيل تعديل الإعدادات من مكان واحد بدون تغيير كل الملفات |
| ما معنى TEMPERATURE = 0.7؟ | تتحكم في عشوائية النموذج. 0=ثابت متوقع، 1=متنوع إبداعي |
| ما معنى RAG_TOP_K = 3؟ | نأخذ أقرب 3 نتائج من قاعدة المعرفة |
| ليش CHUNK_SIZE = 400؟ | النصوص الطويلة تُقسم لقطع صغيرة لدقة البحث |

---

## 📁 الملف 2: `simple_bot.py` — البوت البسيط (59 سطر) ⭐⭐

> **الهدف:** الإصدار الأول — شات بوت بقواعد ثابتة (Rule-Based).
> **العلاقة:** نقطة البداية قبل تطويره للنظام الذكي.

```python
import time                                  # سطر 1: مكتبة الوقت (لعرض الساعة)

try:                                         # سطر 3: حاول...
    import gradio as gr                      # سطر 4: استيراد مكتبة الواجهة
except ImportError:                          # سطر 5: لو مش مثبتة
    import subprocess                        # سطر 6: مكتبة تنفيذ أوامر
    import sys                               # سطر 7: معلومات بايثون
    print("جاري تثبيت مكتبة Gradio...")       # سطر 8
    subprocess.check_call([sys.executable, "-m", "pip", "install", "gradio"])
    # سطر 9: ينفذ: python -m pip install gradio
    # sys.executable = مسار بايثون الحالي
    import gradio as gr                      # سطر 10: استوردها بعد التثبيت
```

> **النمط:** حاول استيراد ← لو فشل ← ثبّت تلقائياً ← استورد مرة ثانية

```python
def bot_response(message, history):          # سطر 12: دالة الرد
    # message = رسالة المستخدم الحالية
    # history = قائمة الرسائل السابقة (يمررها Gradio تلقائياً)

    lower_input = message.lower()            # سطر 13: "Hello" يصير "hello"

    if len(history) == 0:                    # سطر 16: أول رسالة؟
        if 'اسم' in lower_input or 'مين' in lower_input:  # سطر 17
             return "أنا روبوت المساعد..."
        return f"أهلاً بك!..."               # سطر 19: ترحيب

    # سلسلة قواعد if/elif/else ←← هذا هو "الذكاء" المحدود
    if lower_input in ['خروج', 'سلام', 'exit', 'quit']:  # سطر 21
        return "إلى اللقاء!..."
    elif 'مرحبا' in lower_input or 'هلا' in lower_input:  # سطر 23
        return "أهلاً بك! كيف حالك؟"
    elif 'كيف حالك' in lower_input or 'شلونك' in lower_input:  # سطر 25
        return "أنا مجرد برنامج حاسوبي..."
    elif 'وقت' in lower_input or 'الساعة' in lower_input:  # سطر 33
        current_time = time.strftime("%H:%M:%S")  # سطر 34: الوقت بتنسيق HH:MM:SS
        return f"الساعة الآن هي {current_time}."
    else:                                    # سطر 36: لو ما طابق أي قاعدة
        return "عذراً، لم أفهم..."           # سطر 37: ← هذا أكبر عيب!
```

```python
custom_css = """                             # سطر 40: CSS لدعم العربية
.gradio-container {
    direction: rtl;                          # اتجاه من اليمين لليسار
    font-family: 'Segoe UI', Tahoma, ...;
}
"""

with gr.Blocks(title="الروبوت المساعد") as demo:  # سطر 47: إنشاء الواجهة
    gr.Markdown("# الروبوت المساعد\n...")     # سطر 48: عنوان

    chat = gr.ChatInterface(                 # سطر 50: واجهة محادثة جاهزة
         fn=bot_response,                    # سطر 51: ربط دالة الرد
         examples=["مرحبا", "كيف حالك؟"],    # سطر 52: أمثلة قابلة للضغط
    )

if __name__ == "__main__":                   # سطر 55: لو شُغّل مباشرة
    print("البرنامج قيد التشغيل...")
    demo.launch(inbrowser=True, css=custom_css)  # سطر 58: شغّل وافتح المتصفح
```

### 🎯 أسئلة متوقعة:

| السؤال | الإجابة |
|--------|---------|
| ما نوع هذا البوت؟ | Rule-Based — قائم على قواعد if/elif ثابتة |
| ما عيوبه؟ | لا يفهم أسئلة جديدة، لا يتعلم، كل إجابة مبرمجة يدوياً |
| ما الفرق عن النظام المتقدم؟ | المتقدم يستخدم LLM (يفهم اللغة) + RAG (يبحث) + CoT (يفكر) |
| ليش lower()؟ | لمطابقة الكلمات بغض النظر عن حجم الأحرف |

---

## 📁 الملف 3: `app.py` — الخادم الرئيسي (79 سطر) ⭐⭐

> **الهدف:** نقطة الدخول للنظام المتقدم. يربط الواجهة بالمحركات.
> **التقنية:** Flask (إطار عمل ويب ببايثون).

```python
"""الخادم الرئيسي — Flask API"""              # سطر 1-4

from flask import Flask, request, jsonify, send_from_directory  # سطر 5
# Flask = إطار الويب
# request = بيانات الطلب الواردة
# jsonify = تحويل dict لـ JSON
# send_from_directory = إرسال ملفات HTML

from flask_cors import CORS                  # سطر 6: حل مشكلة CORS
# CORS = يسمح للواجهة بالتواصل مع الخادم

import os                                    # سطر 7
import config                                # سطر 8

app = Flask(__name__, static_folder="ui", static_url_path="")  # سطر 10
# إنشاء تطبيق Flask
# static_folder="ui" = مجلد الملفات الثابتة (HTML)
# __name__ = اسم الملف (يساعد Flask يحدد المسارات)

CORS(app)                                    # سطر 11: تفعيل CORS
```

```python
# ===== تهيئة المحركات =====                 # سطر 13-28
print("=" * 50)                              # طباعة 50 علامة =
print(">>> Starting Aya AI System...")

from llm_engine import LLMEngine             # سطر 19: استيراد المحركات
from rag_engine import RAGEngine             # سطر 20
from reasoning_engine import ReasoningEngine # سطر 21

llm = LLMEngine()                            # سطر 23: ⭐ إنشاء محرك اللغة
rag = RAGEngine()                            # سطر 24: ⭐ إنشاء محرك RAG
brain = ReasoningEngine(llm, rag)            # سطر 25: ⭐ إنشاء "العقل"
# brain يأخذ llm و rag ويستخدمهم معاً!

print("\n[OK] All engines ready!")
print(f">>> Open browser at: http://localhost:{config.PORT}")
```

> [!IMPORTANT]
> **الأسطر 23-25 هي قلب النظام!**
> 1. `LLMEngine` — يولّد النصوص (الفم)
> 2. `RAGEngine` — يبحث في قاعدة المعرفة (الذاكرة)
> 3. `ReasoningEngine` — يفكر ويراجع (العقل) — يستخدم الاثنين

```python
@app.route("/")                              # سطر 31: عند زيارة الصفحة الرئيسية
def serve_ui():
    return send_from_directory("ui", "index.html")  # أرسل الواجهة

@app.route("/api/chat", methods=["POST"])    # سطر 36: ⭐ نقطة المحادثة
def chat():
    data = request.get_json()                # سطر 39: استخراج JSON
    user_message = data.get("message", "").strip()  # سطر 40: أخذ الرسالة
    # .get("message", "") = لو مش موجود ارجع ""
    # .strip() = ازل المسافات الزائدة

    if not user_message:                     # سطر 42: رسالة فارغة؟
        return jsonify({"error": "الرسالة فارغة"}), 400  # خطأ 400

    use_reflection = len(user_message) > 30  # سطر 46: مراجعة ذاتية للرسائل الطويلة فقط
    result = brain.think_and_respond(user_message, use_reflection=use_reflection)
    # سطر 47: ⭐⭐ هنا كل السحر! RAG ← CoT ← توليد ← مراجعة

    return jsonify({                         # سطر 49: إرجاع النتيجة
        "answer": result["answer"],          # الإجابة
        "rag_used": bool(result["rag_context"]),  # هل استُخدم RAG؟
        "reflection_used": result["had_reflection"],  # هل تمت المراجعة؟
    })

@app.route("/api/clear", methods=["POST"])   # سطر 56: مسح المحادثة
def clear():
    brain.clear_history()
    return jsonify({"status": "تم مسح المحادثة"})

@app.route("/api/status", methods=["GET"])   # سطر 63: حالة النظام
def status():
    return jsonify({
        "status": "online",
        "model": config.LOCAL_MODEL,
        "knowledge_chunks": len(rag.documents),  # عدد القطع في القاعدة
        "mode": "محلي — بدون API",
    })

if __name__ == "__main__":                   # سطر 74
    os.makedirs("data", exist_ok=True)       # أنشئ المجلدات لو مش موجودة
    os.makedirs("knowledge", exist_ok=True)
    os.makedirs("ui", exist_ok=True)
    app.run(host=config.HOST, port=config.PORT, debug=False)  # سطر 78: شغّل الخادم!
```

### 🎯 أسئلة متوقعة:

| السؤال | الإجابة |
|--------|---------|
| ما هو Flask؟ | إطار عمل ويب خفيف ببايثون لبناء APIs |
| ما معنى @app.route؟ | Decorator يربط رابط URL بدالة |
| ما الفرق بين GET و POST؟ | GET لجلب بيانات، POST لإرسال بيانات |
| ليش المراجعة بس لرسائل أكبر من 30 حرف؟ | الرسائل القصيرة بسيطة لا تحتاج مراجعة، والمراجعة تبطئ الرد |

---

## 📁 الملف 4: `ingest.py` — تغذية قاعدة المعرفة (58 سطر) ⭐⭐⭐

> **الهدف:** ملء قاعدة المعرفة بنصوص يبحث فيها RAG.
> **يُشغَّل مرة واحدة** قبل تشغيل النظام أول مرة.

```python
"""سكربت تغذية قاعدة المعرفة"""               # سطر 1-4
import os                                    # سطر 5
from rag_engine import RAGEngine             # سطر 6

def ingest_text_file(rag, filepath):         # سطر 9: إضافة ملف نصي واحد
    with open(filepath, "r", encoding="utf-8") as f:  # سطر 10: فتح للقراءة
        text = f.read()                      # سطر 11: قراءة كل المحتوى
    chunks = rag.chunk_text(text)            # سطر 12: تقسيم لقطع صغيرة
    count = rag.add_documents(chunks)        # سطر 13: إضافة للقاعدة
    print(f"  [OK] {count} chunks from: {os.path.basename(filepath)}")
    return count

def ingest_folder(rag, folder_path):         # سطر 18: معالجة مجلد كامل
    total = 0
    for filename in os.listdir(folder_path): # سطر 20: حلقة على الملفات
        if filename.endswith((".txt", ".md")):  # سطر 21: فقط .txt و .md
            total += ingest_text_file(rag, os.path.join(folder_path, filename))
    return total

def main():                                  # سطر 26
    rag = RAGEngine()                        # سطر 27: إنشاء محرك RAG
    knowledge_dir = os.path.join(os.path.dirname(__file__), "knowledge")
    # سطر 28: مسار مجلد knowledge (بجانب هذا الملف)
    os.makedirs(knowledge_dir, exist_ok=True)

    base_knowledge = [                       # سطر 31: ⭐ المعرفة الأساسية المبرمجة
        "الذكاء الاصطناعي هو فرع من علوم الحاسب...",
        "التعلم العميق هو فرع من التعلم الالي...",
        "معمارية المحولات Transformers...",
        "نماذج اللغة الكبيرة LLMs...",
        "التوليد المعزز بالاسترجاع RAG...",
        "بايثون هي لغة برمجة عالية المستوى...",
        "سلسلة الافكار Chain-of-Thought...",
        "FAISS هي مكتبة طورتها Meta...",
        "الضبط الدقيق Fine-tuning...",
        "التعلم المعزز من الملاحظات البشرية RLHF...",
    ]
    # 10 نصوص أساسية عن الذكاء الاصطناعي

    count = rag.add_documents(base_knowledge)  # سطر 45: ⭐ إضافتها للقاعدة
    # هنا يحصل: نص ← متجهات ← تخزين في FAISS

    if os.listdir(knowledge_dir):            # سطر 48: لو في ملفات إضافية
        folder_count = ingest_folder(rag, knowledge_dir)  # أضفها أيضاً

    print(f"\n[DONE] Total: {len(rag.documents)} chunks")

if __name__ == "__main__":
    main()
```

### 🎯 أسئلة متوقعة:

| السؤال | الإجابة |
|--------|---------|
| ما هدف هذا الملف؟ | تعبئة قاعدة المعرفة بنصوص يبحث فيها RAG عند الإجابة |
| ليش نقسم النصوص؟ | نماذج التضمين لها حد أقصى، والقطع الصغيرة تعطي بحث أدق |
| يمكن إضافة معرفة جديدة؟ | نعم، ضع ملفات في مجلد knowledge وأعد تشغيل ingest.py |

---

## 📁 الملف 5: `rag_engine.py` — محرك RAG (103 سطر) ⭐⭐⭐⭐

> **الهدف:** نظام RAG كامل — يبحث في قاعدة معرفة ويجد المعلومات المتعلقة بالسؤال.
> **هذا أهم ملف من حيث خوارزميات الذكاء الاصطناعي!**

```python
"""محرك التوليد المعزز بالاسترجاع (RAG Engine)"""  # سطر 1-4

import os                                    # سطر 5
import pickle                                # سطر 6: حفظ/تحميل كائنات بايثون كملفات
import numpy as np                           # سطر 7: عمليات رياضية على مصفوفات
import faiss                                 # سطر 8: مكتبة Meta للبحث المتجهي
from sentence_transformers import SentenceTransformer  # سطر 9: تحويل نص لمتجهات
import config                                # سطر 10
```

### المُنشئ `__init__`:
```python
class RAGEngine:                             # سطر 13
    """نظام RAG كامل: تضمين + تخزين متجهي + استرجاع دلالي"""

    def __init__(self):                      # سطر 16
        print("[*] جاري تحميل نموذج التضمين...")
        self.embedder = SentenceTransformer(config.EMBEDDING_MODEL)
        # سطر 18: ⭐ إنشاء نموذج التضمين
        # يحول: "ما هو الذكاء الاصطناعي" ← [0.12, -0.45, 0.78, ...]
        # نص بشري ← مصفوفة أرقام تمثل المعنى

        self.dimension = self.embedder.get_sentence_embedding_dimension()
        # سطر 19: حجم المتجه (مثلاً 384 رقم لكل نص)

        self.index = None                    # سطر 20: فهرس FAISS
        self.documents = []                  # سطر 21: النصوص الأصلية
        self._load_or_create_index()         # سطر 22: تحميل أو إنشاء الفهرس
        print(f"[OK] RAG جاهز -- {len(self.documents)} مقطع")
```

### تحميل/إنشاء الفهرس:
```python
    def _load_or_create_index(self):         # سطر 25
        index_path = f"{config.FAISS_INDEX_PATH}.faiss"   # سطر 27
        docs_path = f"{config.FAISS_INDEX_PATH}_docs.pkl"  # سطر 28

        if os.path.exists(index_path) and os.path.exists(docs_path):
            # سطر 30: لو الملفات موجودة (سبق تشغيل ingest.py)
            self.index = faiss.read_index(index_path)       # حمّل الفهرس
            with open(docs_path, "rb") as f:                # افتح ملف النصوص
                self.documents = pickle.load(f)             # حمّل النصوص
        else:
            # سطر 34: أول مرة — أنشئ فهرس فارغ
            self.index = faiss.IndexFlatIP(self.dimension)
            # ⭐ IndexFlatIP = فهرس يستخدم Inner Product (حاصل الضرب الداخلي)
            # لقياس التشابه بين المتجهات
            self.documents = []
```

### إضافة نصوص:
```python
    def add_documents(self, texts: list[str]):  # سطر 45
        if not texts:                        # سطر 47
            return 0

        prefixed = [f"passage: {t}" for t in texts]
        # سطر 49: ⭐ إضافة "passage: " قبل كل نص
        # مطلوب من نموذج E5 — يميز بين نص مخزّن و سؤال

        embeddings = self.embedder.encode(prefixed, normalize_embeddings=True)
        # سطر 50: ⭐⭐ تحويل كل النصوص لمتجهات!
        # "الذكاء الاصطناعي هو..." ← [0.12, -0.45, 0.78, ...]
        # normalize = توحيد الطول لتحسين المقارنة

        self.index.add(embeddings.astype("float32"))  # سطر 51: إضافة للفهرس
        self.documents.extend(texts)         # سطر 52: حفظ النصوص الأصلية
        self.save()                          # سطر 53: حفظ على القرص
        return len(texts)
```

### ⭐ البحث الدلالي (أهم دالة):
```python
    def search(self, query: str, top_k: int = None) -> list[dict]:  # سطر 56
        """البحث الدلالي — إيجاد المقاطع الأكثر صلة بالسؤال"""
        if self.index.ntotal == 0:           # سطر 58: فهرس فاضي؟
            return []

        top_k = top_k or config.RAG_TOP_K    # سطر 60: 3 نتائج افتراضياً

        query_emb = self.embedder.encode(
            f"query: {query}",               # "query: " للتمييز عن "passage: "
            normalize_embeddings=True
        ).reshape(1, -1).astype("float32")
        # سطر 61-63: ⭐ تحويل السؤال لمتجه
        # reshape(1, -1) = صف واحد (شكل مطلوب لـ FAISS)

        scores, indices = self.index.search(query_emb, min(top_k, self.index.ntotal))
        # سطر 65: ⭐⭐⭐ البحث الفعلي!
        # scores = درجات التشابه [0.95, 0.82, 0.71]
        # indices = أرقام النصوص الأقرب [3, 7, 1]

        results = []
        for j, i in enumerate(indices[0]):   # سطر 67: حلقة على النتائج
            if i != -1:                      # -1 = لا نتيجة
                results.append({
                    "text": self.documents[i],      # النص الأصلي
                    "score": float(scores[0][j])     # درجة التشابه
                })
        return results
```

### بناء السياق للنموذج:
```python
    def get_context(self, query: str) -> str:  # سطر 72
        results = self.search(query)         # ابحث
        if not results:
            return ""
        context_parts = [f"[{i+1}] {r['text']}" for i, r in enumerate(results)]
        # سطر 77: ترقيم النتائج: "[1] نص..." "[2] نص..."
        return "\n\n".join(context_parts)    # سطر 78: دمج بسطرين فارغين
```

### تقسيم النصوص:
```python
    @staticmethod                            # سطر 80: لا تحتاج self
    def chunk_text(text: str) -> list[str]:
        separators = ["\n\n", "\n", ". ", "، ", " "]  # سطر 83
        chunks = []
        current_chunk = ""

        sentences = text.replace("\r\n", "\n").split("\n")  # سطر 87: تقسيم بالأسطر
        for sentence in sentences:           # سطر 88
            sentence = sentence.strip()
            if not sentence:
                continue                     # تخطي الفارغة

            if len(current_chunk) + len(sentence) <= config.CHUNK_SIZE:
                # سطر 92: لو ما تتجاوز 400 حرف ← أضف للقطعة الحالية
                current_chunk += (" " + sentence) if current_chunk else sentence
            else:
                # سطر 94: تتجاوز ← احفظ الحالية وابدأ جديدة
                if current_chunk:
                    chunks.append(current_chunk.strip())
                current_chunk = sentence

        if current_chunk.strip():            # سطر 99: القطعة الأخيرة
            chunks.append(current_chunk.strip())

        return [c for c in chunks if len(c) > 20]
        # سطر 102: ارجع فقط القطع أطول من 20 حرف (تجاهل القصيرة جداً)
```

### 🎯 أسئلة متوقعة:

| السؤال | الإجابة |
|--------|---------|
| ما هو RAG؟ | Retrieval-Augmented Generation — يبحث في معرفة خارجية ثم يغذي النموذج بالنتائج |
| كيف يتحول النص لمتجه؟ | نموذج التضمين (E5) يحول النص لمصفوفة أرقام تمثل معناه. النصوص المتشابهة = متجهات قريبة |
| ليش "passage:" و "query:"؟ | نموذج E5 مصمم هكذا للتمييز بين نص مخزّن وسؤال مطروح |
| ما هو FAISS؟ | مكتبة من Meta للبحث السريع في ملايين المتجهات |
| ما IndexFlatIP؟ | فهرس يقيس التشابه بحاصل الضرب الداخلي — كلما كبر الناتج زاد التشابه |
| ليش نقسم النص؟ | 1) حد أقصى لنموذج التضمين 2) دقة بحث أعلى 3) تمرير فقط الأجزاء ذات الصلة |

---

## 📁 الملف 6: `llm_engine.py` — محرك النموذج اللغوي (84 سطر) ⭐⭐⭐⭐

> **الهدف:** توليد الردود النصية. يدعم Gemini (سحابي) أو Qwen (محلي).
> **هو "الفم" — RAG هو "الذاكرة".**

```python
"""محرك النموذج اللغوي"""                     # سطر 1-3

import torch                                 # سطر 4: مكتبة PyTorch للتعلم العميق
from transformers import AutoModelForCausalLM, AutoTokenizer  # سطر 5
# AutoModelForCausalLM = تحميل نموذج لغوي توليدي تلقائياً
# AutoTokenizer = تحميل المحلل (يحول نص لأرقام والعكس)
# Causal LM = نموذج سببي (يتنبأ بالكلمة التالية بناء على السابقة)

import google.generativeai as genai          # سطر 6: مكتبة Gemini
import config                                # سطر 7
```

### المُنشئ:
```python
class LLMEngine:                             # سطر 10
    """المحرك اللغوي الذكي"""

    def __init__(self):                      # سطر 13
        self.use_gemini = config.USE_GEMINI and config.GEMINI_API_KEY
        # سطر 14: True فقط لو الاثنين متحققين (and = كلاهما)

        self.model_local = None              # سطر 15: النموذج (لم يُحمّل بعد)
        self.tokenizer_local = None          # سطر 16: المحلل

        if self.use_gemini:                  # سطر 18: لو Gemini مفعل
            genai.configure(api_key=config.GEMINI_API_KEY)
            self.model_gemini = genai.GenerativeModel('gemini-1.5-flash')
        else:                                # سطر 23: وإلا
            self._load_local_model()         # سطر 24: حمّل النموذج المحلي
```

### تحميل النموذج المحلي (أهم قسم):
```python
    def _load_local_model(self):             # سطر 26
        model_name = config.LOCAL_MODEL      # "Qwen/Qwen2.5-0.5B-Instruct"

        self.tokenizer_local = AutoTokenizer.from_pretrained(
            model_name, trust_remote_code=True
        )
        # سطر 30-32: ⭐ تحميل المحلل (Tokenizer)
        # يحول: "مرحبا كيف حالك" ← [1534, 892, 2341]  (ترميز)
        # يحول: [1534, 892, 2341] ← "مرحبا كيف حالك"  (فك ترميز)
        # from_pretrained = حمّل محلل مدرب مسبقاً من الإنترنت

        self.model_local = AutoModelForCausalLM.from_pretrained(
            model_name,
            torch_dtype=torch.float32,       # أرقام 32-bit (للـ CPU)
            device_map="cpu",                # شغّل على المعالج المركزي
            trust_remote_code=True,
        )
        # سطر 33-38: ⭐ تحميل النموذج نفسه
        # 500 مليون معامل (parameter/weight)
        # كل معامل = رقم تم تعلمه أثناء التدريب

        self.model_local.eval()
        # سطر 39: ⭐ وضع التقييم = إيقاف Dropout
        # Dropout = تقنية تدريب — نوقفها عند الاستخدام
```

### الدالة الرئيسية:
```python
    def generate(self, system_prompt: str, user_message: str,
                 history: list | None = None) -> str:
        # سطر 42: ⭐ دالة التوليد الرئيسية
        # system_prompt = تعليمات النظام (شخصية البوت)
        # user_message = رسالة المستخدم
        # history = سجل المحادثة السابقة (اختياري)

        if self.use_gemini:
            return self._generate_gemini(system_prompt, user_message, history)
        else:
            return self._generate_local(system_prompt, user_message, history)
```

### التوليد المحلي (الأهم):
```python
    def _generate_local(self, system, user, history):  # سطر 63
        messages = [{"role": "system", "content": system}]
        # سطر 65: ⭐ بناء قائمة الرسائل
        # أول رسالة = system prompt (شخصية البوت)

        if history:
            messages.extend(history[-10:])
            # سطر 67: أضف آخر 10 رسائل من المحادثة
            # [-10:] = آخر 10 (لتقليل الحجم)

        messages.append({"role": "user", "content": user})
        # سطر 68: أضف رسالة المستخدم الحالية

        text = self.tokenizer_local.apply_chat_template(
            messages, tokenize=False, add_generation_prompt=True
        )
        # سطر 70-72: ⭐ تحويل الرسائل لتنسيق يفهمه النموذج
        # يصير شكل النص:
        # <|system|> أنت آيا... 
