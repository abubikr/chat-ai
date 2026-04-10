"""
إعدادات مشروع آيا — الشات بوت الذكي
نظام ذاتي بالكامل — بدون API خارجي
"""

# ======== النموذج اللغوي ========
LOCAL_MODEL = "Qwen/Qwen2.5-0.5B-Instruct"  # ~1GB — يعمل على CPU
GEMINI_API_KEY = ""  # ضع مفتاحك هنا للاستفادة من Gemini
USE_GEMINI = False    # اجعلها True إذا كنت تريد استخدام Gemini

# ======== إعدادات RAG ========
EMBEDDING_MODEL = "intfloat/multilingual-e5-small"  # خفيف ويدعم العربية
FAISS_INDEX_PATH = "data/faiss_index"
CHUNK_SIZE = 600       # حجم أكبر للمقاطع = سياق أغنى
CHUNK_OVERLAP = 80     # تداخل أكبر لضمان عدم فقدان المعلومات
RAG_TOP_K = 5          # استرجاع 5 مقاطع بدلاً من 3

# ======== إعدادات التوليد ========
MAX_OUTPUT_TOKENS = 1024   # إجابات أطول وأشمل
TEMPERATURE = 0.7
TOP_P = 0.9

# ======== إعدادات الخادم ========
HOST = "0.0.0.0"
PORT = 5000

# ======== إعدادات المحادثات ========
MAX_HISTORY = 30       # عدد الرسائل المحفوظة في السجل
SUGGESTED_QUESTIONS = [
    "ما هو الذكاء الاصطناعي وما أنواعه؟",
    "اشرح لي كيف تعمل معمارية Transformers",
    "ما الفرق بين GPT و BERT و T5؟",
    "كيف يعمل نظام RAG؟",
    "ما هي سلسلة الأفكار Chain-of-Thought؟",
    "اشرح التعلم العميق وأنواع الشبكات العصبية",
]
