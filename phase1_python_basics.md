# 🐍 المرحلة 1: أساسيات بايثون — من عيون مبرمج C++

> [!NOTE]
> أنت تعرف C++ — وهذا يعني أنك تفهم 70% من المفاهيم أصلاً!
> الفرق فقط في **طريقة الكتابة**. بايثون أبسط وأقصر بكثير.

---

## 1. لماذا بايثون في الذكاء الاصطناعي؟ 🤔

قبل ما ندخل في الكود، لازم تفهم **ليش** بايثون هي ملكة الذكاء الاصطناعي:

### الأسباب الرئيسية:

| السبب | التوضيح |
|-------|---------|
| **سهولة القراءة** | الكود يُقرأ كأنه إنجليزي — مثالية للباحثين غير المبرمجين |
| **مكتبات ضخمة** | PyTorch, TensorFlow, Transformers, FAISS — كلها ببايثون |
| **النمذجة السريعة** | تكتب فكرة وتجربها في دقائق (بدون compile) |
| **مجتمع هائل** | أكبر مجتمع في مجال AI/ML — أي مشكلة لها حل جاهز |
| **التكامل** | تتكامل بسهولة مع C/C++ للأداء العالي (NumPy مكتوب بـ C!) |

### في مشروعنا بالذات:
- **`transformers`** — مكتبة من Hugging Face لتحميل النماذج اللغوية
- **`sentence-transformers`** — لتحويل النصوص إلى متجهات (vectors)
- **`faiss`** — مكتبة فيسبوك للبحث السريع في المتجهات
- **`flask`** — لإنشاء خادم ويب (API)
- **`torch`** — مكتبة PyTorch للتعلم العميق

> لو كنت تسوي نفس المشروع بـ C++ كان احتجت أشهر بدل أيام!

---

## 2. الفروقات الجوهرية بين بايثون و C++ ⚡

### 2.1 — لا أقواس معقوصة `{}` — المسافات البادئة (Indentation) هي القانون!

```cpp
// C++
if (x > 5) {
    cout << "كبير";
    cout << "جداً";
}
```

```python
# Python
if x > 5:
    print("كبير")
    print("جداً")
```

> [!CAUTION]
> **في بايثون المسافات البادئة (4 مسافات أو Tab) هي اللي تحدد بداية ونهاية البلوك!**
> لو غلطت في المسافات = خطأ `IndentationError`
> في C++ الأقواس `{}` هي اللي تحدد، المسافات للجمال بس. في بايثون المسافات **إلزامية**.

### 2.2 — لا فاصلة منقوطة `;`

```cpp
// C++
int x = 5;
string name = "أحمد";
```

```python
# Python
x = 5
name = "أحمد"
```

### 2.3 — لا تعريف نوع المتغير

```cpp
// C++ — يجب تحديد النوع
int age = 20;
string name = "أحمد";
double gpa = 3.5;
bool passed = true;
```

```python
# Python — النوع يتحدد تلقائياً
age = 20          # int
name = "أحمد"     # str
gpa = 3.5         # float
passed = True     # bool (لاحظ: T كبيرة)
```

> بايثون **dynamically typed** — النوع يتحدد وقت التشغيل، مو وقت الكتابة.

### 2.4 — لا `main()` إلزامي

```cpp
// C++ — لازم main
int main() {
    cout << "مرحبا" << endl;
    return 0;
}
```

```python
# Python — اكتب مباشرة!
print("مرحبا")

# لكن الممارسة الجيدة:
if __name__ == "__main__":
    print("مرحبا")
```

> **`if __name__ == "__main__":`** — هذا السطر يعني: "نفذ الكود هذا بس لو الملف شُغّل مباشرة، مو لو تم استيراده من ملف ثاني"
> 
> ستجده في: `app.py` سطر 74 و `ingest.py` سطر 56

### 2.5 — الطباعة

```cpp
// C++
cout << "العمر: " << age << " سنة" << endl;
```

```python
# Python — عدة طرق
print("العمر:", age, "سنة")          # طريقة 1: فاصلة
print("العمر: " + str(age) + " سنة") # طريقة 2: دمج نصوص
print(f"العمر: {age} سنة")           # طريقة 3: f-string ⭐ الأكثر استخداماً
```

> **f-string** هي الأهم! تبدأ بحرف `f` قبل علامة التنصيص، وتكتب المتغيرات داخل `{}`
> 
> مثال من المشروع (`app.py` سطر 27):
> ```python
> print(f">>> Open browser at: http://localhost:{config.PORT}")
> ```

---

## 3. أنواع البيانات الأساسية 📦

### 3.1 — الأنواع البسيطة

```python
# ===== الأرقام =====
x = 10            # int — عدد صحيح
y = 3.14          # float — عدد عشري

# ===== النصوص (Strings) =====
name = "أحمد"           # نص عادي
bio = """نص
على عدة
أسطر"""                 # نص متعدد الأسطر بثلاث علامات تنصيص

# ===== المنطقي =====
is_active = True   # True أو False (بحرف كبير!)
```

> **النص متعدد الأسطر `"""`** مهم جداً — يُستخدم في المشروع كثيراً!
> مثال من `reasoning_engine.py`:
> ```python
> SYSTEM_PROMPT_BASE = """أنت "آيا"، مساعد ذكي متقدم ناطق بالعربية.
> صفاتك:
> - تفكر بعمق وتحلل الأسئلة قبل الإجابة
> ..."""
> ```

### 3.2 — القوائم (Lists) — تعادل `vector` في C++

```python
# إنشاء قائمة
fruits = ["تفاح", "موز", "برتقال"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "نص", True, 3.14]    # يمكن خلط الأنواع!

# الوصول للعناصر (مثل C++ بالضبط)
print(fruits[0])    # "تفاح"
print(fruits[-1])   # "برتقال" — الأخير! (ميزة بايثون)

# إضافة عنصر
fruits.append("عنب")         # مثل push_back في C++

# طول القائمة
print(len(fruits))           # 4 — مثل .size() في C++

# تقطيع (Slicing) — ميزة رهيبة في بايثون!
print(numbers[1:3])   # [2, 3] — من index 1 إلى 2 (3 غير مشمول)
print(numbers[-3:])   # [3, 4, 5] — آخر 3 عناصر
```

> **من المشروع** (`reasoning_engine.py` سطر 87):
> ```python
> self.conversation_history = self.conversation_history[-20:]
> ```
> هذا يعني: احتفظ بآخر 20 رسالة فقط (Slicing!)

### 3.3 — القواميس (Dictionaries) — تعادل `map` في C++

```python
# إنشاء قاموس (مفتاح: قيمة)
student = {
    "name": "أحمد",
    "age": 20,
    "gpa": 3.8
}

# الوصول لقيمة
print(student["name"])         # "أحمد"
print(student.get("name"))     # "أحمد" — أكثر أماناً (لو المفتاح مش موجود ما يعطي خطأ)

# إضافة/تعديل
student["university"] = "جامعة الملك سعود"

# التحقق من وجود مفتاح
if "name" in student:
    print("موجود!")
```

> **من المشروع** (`app.py` سطر 49-53):
> ```python
> return jsonify({
>     "answer": result["answer"],
>     "rag_used": bool(result["rag_context"]),
>     "reflection_used": result["had_reflection"],
> })
> ```
> هذا قاموس يحتوي على نتيجة الرد — يُحوَّل لـ JSON ويُرسل للواجهة.

### 3.4 — None — تعادل `nullptr` في C++

```python
x = None        # لا قيمة
model = None     # النموذج لم يُحمَّل بعد

if x is None:
    print("لا يوجد قيمة")
```

> **من المشروع** (`llm_engine.py` سطر 15-16):
> ```python
> self.model_local = None
> self.tokenizer_local = None
> ```

---

## 4. الشروط (if / elif / else) 🔀

```cpp
// C++
if (age >= 18) {
    cout << "بالغ";
} else if (age >= 13) {
    cout << "مراهق";
} else {
    cout << "طفل";
}
```

```python
# Python
if age >= 18:
    print("بالغ")
elif age >= 13:        # elif وليس else if
    print("مراهق")
else:
    print("طفل")
```

### العمليات المنطقية

| C++ | Python | المعنى |
|-----|--------|--------|
| `&&` | `and` | و |
| `\|\|` | `or` | أو |
| `!` | `not` | ليس |
| `==` | `==` | يساوي |
| `!=` | `!=` | لا يساوي |

```python
# من المشروع (simple_bot.py سطر 23):
if 'مرحبا' in lower_input or 'هلا' in lower_input or 'hello' in lower_input:
    return "أهلاً بك! كيف حالك؟"
```

> **`in`** — عامل قوي جداً في بايثون! يتحقق هل العنصر موجود في نص أو قائمة:
> ```python
> "بايثون" in "أحب بايثون"    # True
> 5 in [1, 2, 3, 4, 5]        # True
> ```

---

## 5. الحلقات (Loops) 🔄

### 5.1 — حلقة for

```cpp
// C++ — حلقة تقليدية
for (int i = 0; i < 5; i++) {
    cout << i << endl;
}
// C++ — range-based
for (string& fruit : fruits) {
    cout << fruit << endl;
}
```

```python
# Python — range
for i in range(5):          # 0, 1, 2, 3, 4
    print(i)

# Python — مباشرة على القائمة
for fruit in fruits:
    print(fruit)

# مع الترقيم (enumerate) — مهم!
for i, fruit in enumerate(fruits):
    print(f"{i}: {fruit}")
```

> **من المشروع** (`rag_engine.py` سطر 67-69):
> ```python
> for j, i in enumerate(indices[0]):
>     if i != -1:
>         results.append({"text": self.documents[i], "score": float(scores[0][j])})
> ```
> هنا `enumerate` تعطينا الرقم `j` مع القيمة `i` في كل دورة.

### 5.2 — حلقة while

```python
# مثل C++ بالضبط لكن بدون أقواس
count = 0
while count < 5:
    print(count)
    count += 1      # لا يوجد ++ في بايثون!
```

> [!WARNING]
> **بايثون ما فيها `count++`!** لازم تكتب `count += 1`

---

## 6. الدوال (Functions) 🔧

### 6.1 — تعريف دالة

```cpp
// C++
int add(int a, int b) {
    return a + b;
}
```

```python
# Python
def add(a, b):
    return a + b
```

> **`def`** = "define" — بداية تعريف الدالة.
> لا تكتب نوع الإرجاع ولا أنواع المعاملات (اختياري).

### 6.2 — معاملات افتراضية (Default Parameters)

```python
def greet(name, greeting="مرحباً"):
    return f"{greeting} يا {name}!"

print(greet("أحمد"))             # "مرحباً يا أحمد!"
print(greet("أحمد", "أهلاً"))    # "أهلاً يا أحمد!"
```

> **من المشروع** (`rag_engine.py` سطر 56):
> ```python
> def search(self, query: str, top_k: int = None) -> list[dict]:
> ```
> `top_k` له قيمة افتراضية `None` — لو ما مررت قيمة، يأخذ `None`.

### 6.3 — إرجاع عدة قيم

```python
def get_info():
    return "أحمد", 20, 3.8    # يمكن إرجاع عدة قيم!

name, age, gpa = get_info()    # فك التعبئة (Unpacking)
```

### 6.4 — Type Hints — تلميحات الأنواع (اختيارية لكن مفيدة)

```python
def add(a: int, b: int) -> int:
    return a + b

def search(self, query: str, top_k: int = None) -> list[dict]:
    # query من نوع str
    # top_k من نوع int
    # ترجع list من dict
    ...
```

> هذه ليست إلزامية في بايثون — فقط **توثيق** يساعد القارئ.
> **من المشروع** (`llm_engine.py` سطر 42):
> ```python
> def generate(self, system_prompt: str, user_message: str, history: list | None = None) -> str:
> ```
> `list | None` يعني: إما `list` أو `None`.

---

## 7. البرمجة كائنية التوجه (OOP) — الأهم! 🏗️

> [!IMPORTANT]
> **هذا القسم الأهم لأن المشروع بالكامل مبني على كلاسات!**
> `LLMEngine`, `RAGEngine`, `ReasoningEngine` — كلها كلاسات.

### 7.1 — تعريف كلاس

```cpp
// C++
class Student {
public:
    string name;
    int age;
    
    Student(string n, int a) {
        name = n;
        age = a;
    }
    
    void introduce() {
        cout << "أنا " << name << " عمري " << age << endl;
    }
};

// الاستخدام
Student s("أحمد", 20);
s.introduce();
```

```python
# Python
class Student:
    def __init__(self, name, age):     # المُنشئ (Constructor)
        self.name = name                # متغير الكائن
        self.age = age
    
    def introduce(self):               # دالة عضو (Method)
        print(f"أنا {self.name} عمري {self.age}")

# الاستخدام
s = Student("أحمد", 20)     # لا حاجة لـ new!
s.introduce()
```

### 🔑 النقاط الحرجة:

| الموضوع | C++ | Python |
|---------|-----|--------|
| المُنشئ | `ClassName()` | `__init__(self)` |
| الإشارة للكائن | ضمنية (يعرف `this`) | **صريحة** — لازم تكتب `self` |
| استدعاء عضو من داخل الكلاس | `name` أو `this->name` | **`self.name`** دائماً |
| إنشاء كائن | `Student s("أحمد", 20);` | `s = Student("أحمد", 20)` |

> [!CAUTION]
> **`self`** هو أهم مفهوم في بايثون OOP!
> - كل method (دالة داخل كلاس) لازم أول parameter يكون `self`
> - `self` يشير للكائن نفسه (مثل `this` في C++)
> - لازم تكتبه صريحاً عكس C++ اللي فيه ضمني
> - عند الاستدعاء: `obj.method()` — بايثون يمرر `self` تلقائياً

### 7.2 — مثال عملي من المشروع

```python
# من llm_engine.py
class LLMEngine:
    """المحرك اللغوي الذكي"""       # Docstring — توثيق الكلاس

    def __init__(self):              # المُنشئ
        self.use_gemini = config.USE_GEMINI and config.GEMINI_API_KEY
        self.model_local = None       # متغير عضو = None (لا شيء حالياً)
        self.tokenizer_local = None
        
        if self.use_gemini:           # لو Gemini مفعّل
            self._load_gemini()       # حمّل Gemini
        else:
            self._load_local_model()  # حمّل النموذج المحلي

    def _load_local_model(self):     # _ بالبداية = خاصة (private)
        ...

    def generate(self, system_prompt, user_message, history=None):
        ...                          # دالة عامة (public)
```

> - **`__init__`** = المُنشئ — يُنفذ تلقائياً عند إنشاء الكائن
> - **`self.xxx`** = متغير ينتمي للكائن (instance variable)
> - **`_method`** (بشرطة سفلية واحدة) = اتفاق أنها خاصة (private convention)
> - **`"""نص"""`** بعد تعريف الكلاس/دالة = **Docstring** — توثيق

### 7.3 — كيف تتصل الكلاسات مع بعض (التركيب - Composition)

```python
# من app.py سطر 23-25
llm = LLMEngine()                    # إنشاء كائن من محرك اللغة
rag = RAGEngine()                    # إنشاء كائن من محرك RAG
brain = ReasoningEngine(llm, rag)    # تمرير الكائنين لمحرك الاستنتاج

# من reasoning_engine.py سطر 37-40
class ReasoningEngine:
    def __init__(self, llm_engine, rag_engine=None):
        self.llm = llm_engine        # حفظ مرجع لمحرك اللغة
        self.rag = rag_engine        # حفظ مرجع لمحرك RAG
        self.conversation_history = []
```

> هذا يسمى **Composition** — كلاس يحتوي على كائنات من كلاسات أخرى.
> `ReasoningEngine` يحتوي على `LLMEngine` + `RAGEngine` ويستخدمهم.

---

## 8. الاستيراد (Import) 📥

### 8.1 — أنواع الاستيراد

```python
# 1. استيراد مكتبة كاملة
import os
import time
os.makedirs("folder")       # استخدام: اسم_المكتبة.الدالة()

# 2. استيراد شيء محدد من مكتبة
from flask import Flask, request, jsonify
app = Flask(__name__)        # استخدام مباشر بدون اسم المكتبة

# 3. استيراد من ملف محلي (في نفس المجلد)
import config               # يستورد config.py
from rag_engine import RAGEngine    # يستورد كلاس RAGEngine من rag_engine.py

# 4. استيراد مع تسمية بديلة
import numpy as np           # np اختصار لـ numpy
import torch
```

### 8.2 — ملفات المشروع تستورد بعضها

```mermaid
graph LR
    App["app.py"] -->|import| LLM["llm_engine.py"]
    App -->|import| RAG["rag_engine.py"]
    App -->|import| Brain["reasoning_engine.py"]
    App -->|import| Config["config.py"]
    LLM -->|import| Config
    RAG -->|import| Config
    Ingest["ingest.py"] -->|import| RAG
```

> كل ملف يستورد `config.py` — لأنه يحتوي على إعدادات مشتركة.

---

## 9. معالجة الأخطاء (try / except) 🛡️

```cpp
// C++
try {
    // كود قد يسبب خطأ
} catch (exception& e) {
    cout << e.what();
}
```

```python
# Python
try:
    result = 10 / 0
except ZeroDivisionError:
    print("لا يمكن القسمة على صفر!")
except Exception as e:           # أي خطأ آخر
    print(f"خطأ: {e}")
```

> **من المشروع** (`simple_bot.py` سطر 3-10):
> ```python
> try:
>     import gradio as gr          # حاول استيراد المكتبة
> except ImportError:              # لو مش مثبتة
>     import subprocess
>     import sys
>     subprocess.check_call([sys.executable, "-m", "pip", "install", "gradio"])
>     import gradio as gr          # ثبتها ثم استوردها
> ```
> هذا نمط ذكي: حاول استيراد المكتبة، لو مش موجودة ثبتها تلقائياً!

---

## 10. List Comprehension — الاختصارات الذكية ✨

هذي ميزة حصرية لبايثون — كتابة حلقة وتصفية في سطر واحد!

```python
# الطريقة العادية
squares = []
for i in range(5):
    squares.append(i ** 2)
# النتيجة: [0, 1, 4, 9, 16]

# List Comprehension — نفس الشيء في سطر واحد!
squares = [i ** 2 for i in range(5)]

# مع شرط (تصفية)
even = [i for i in range(10) if i % 2 == 0]
# النتيجة: [0, 2, 4, 6, 8]
```

> **من المشروع** (`rag_engine.py` سطر 77):
> ```python
> context_parts = [f"[{i+1}] {r['text']}" for i, r in enumerate(results)]
> ```
> هذا يبني قائمة من النصوص المرقمة من نتائج البحث.
>
> وكذلك (`rag_engine.py` سطر 102):
> ```python
> return [c for c in chunks if len(c) > 20]
> ```
> ارجع فقط القطع اللي طولها أكبر من 20 حرف.

---

## 11. الـ Decorators (المزخرفات) 🎀

الـ Decorator يبدأ بعلامة `@` ويوضع فوق الدالة — يضيف سلوك إضافي:

```python
# من app.py
@app.route("/api/chat", methods=["POST"])    # هذا Decorator
def chat():
    ...
```

> **`@app.route("/api/chat")`** يعني: لما أحد يرسل طلب POST لـ `/api/chat`، نفّذ الدالة `chat()`.
> لا تحتاج تفهم كيف يعمل من الداخل — فقط اعرف أنه **يربط رابط URL بدالة**.

وكذلك:
```python
# من rag_engine.py سطر 80
@staticmethod
def chunk_text(text: str) -> list[str]:
```

> **`@staticmethod`** يعني: هذي دالة تنتمي للكلاس لكن **لا تحتاج `self`** — تشتغل بدون كائن.
> مثل `static` method في C++.

---

## 12. مفاهيم إضافية تظهر في المشروع 🔍

### 12.1 — `with` (Context Manager)

```python
# C++ style
file = open("data.txt", "r")
text = file.read()
file.close()    # لازم تقفل!

# Python style — أفضل!
with open("data.txt", "r", encoding="utf-8") as f:
    text = f.read()
# الملف يُغلق تلقائياً هنا!
```

> **`with`** تضمن إغلاق الملف حتى لو حدث خطأ.
> من المشروع (`ingest.py` سطر 10-11):
> ```python
> with open(filepath, "r", encoding="utf-8") as f:
>     text = f.read()
> ```

### 12.2 — `torch.no_grad()` — إيقاف حساب التدرجات

```python
# من llm_engine.py سطر 75-80
with torch.no_grad():
    outputs = self.model_local.generate(...)
```

> في التعلم العميق: عند **التدريب** نحتاج التدرجات (gradients) لتحديث الأوزان.
> عند **الاستنتاج** (الاستخدام) لا نحتاجها — `torch.no_grad()` يوفر ذاكرة وسرعة.

### 12.3 — `**kwargs` (تمرير معاملات كقاموس)

```python
# من llm_engine.py سطر 76-80
outputs = self.model_local.generate(
    **inputs,              # فك تعبئة القاموس inputs وتمرير محتوياته كمعاملات
    max_new_tokens=512,
    temperature=0.7,
)
```

> **`**inputs`** يعني: "فك القاموس `inputs` ومرر كل مفتاح:قيمة كمعامل منفصل"
> مثلاً لو `inputs = {"input_ids": [1,2,3]}` يصير كأنك كتبت `input_ids=[1,2,3]`

### 12.4 — `.strip()` و `.lower()`

```python
text = "  مرحبا  "
text.strip()     # "مرحبا" — يحذف المسافات من البداية والنهاية
text.lower()     # يحول لأحرف صغيرة (للإنجليزي)

# من simple_bot.py سطر 13
lower_input = message.lower()    # "Hello" → "hello"
```

### 12.5 — `.endswith()` و `.startswith()`

```python
filename = "report.txt"
filename.endswith(".txt")       # True
filename.endswith((".txt", ".md"))   # True — يقبل tuple!

# من ingest.py سطر 21
if filename.endswith((".txt", ".md")):
```

---

## 13. ملخص المقارنة السريعة 📊

| المفهوم | C++ | Python |
|---------|-----|--------|
| نهاية السطر | `;` | لا شيء |
| البلوك | `{ }` | مسافات بادئة |
| المتغيرات | `int x = 5;` | `x = 5` |
| الشرط | `if (x > 5)` | `if x > 5:` |
| else if | `else if` | `elif` |
| حلقة for | `for(int i=0;i<5;i++)` | `for i in range(5):` |
| الدالة | `int func(int a)` | `def func(a):` |
| المُنشئ | `ClassName()` | `__init__(self)` |
| الكائن الحالي | `this` (ضمني) | `self` (صريح) |
| AND/OR | `&&` / `\|\|` | `and` / `or` |
| NOT | `!` | `not` |
| NULL | `nullptr` | `None` |
| طباعة | `cout <<` | `print()` |
| تعليق | `//` أو `/* */` | `#` أو `"""..."""` |
| حجم | `.size()` | `len()` |
| إضافة | `.push_back()` | `.append()` |
| boolean | `true/false` | `True/False` |
| زيادة | `i++` | `i += 1` |

---

## 🎯 تمرين سريع — اختبر فهمك!

اقرأ هذا الكود وحاول تفهم كل سطر:

```python
class Calculator:
    def __init__(self, name="آلة حاسبة"):
        self.name = name
        self.history = []
    
    def add(self, a: int, b: int) -> int:
        result = a + b
        self.history.append(f"{a} + {b} = {result}")
        return result
    
    def get_history(self) -> list[str]:
        return self.history if self.history else ["لا توجد عمليات"]

if __name__ == "__main__":
    calc = Calculator("حاسبتي")
    print(calc.add(5, 3))              # 8
    print(calc.add(10, 20))            # 30
    print(calc.get_history())          # ['5 + 3 = 8', '10 + 20 = 30']
```

> **لو فهمت هذا الكود = فهمت أساسيات بايثون! 🎉**
> لأن المشروع يستخدم نفس الأنماط بالضبط.

---

> [!TIP]
> **الخلاصة:** بايثون = نفس مفاهيم C++ لكن بصياغة أبسط وأقصر.
> ركز على: `self`, `__init__`, `def`, المسافات البادئة، `import`, `with`, `f-string`
> هذي اللب ثمان مفاهيم اللي تبني عليها كل شيء في المشروع.
