# 🔬 المرحلة 2 (تكملة): الملفات المتبقية

---

## 📁 الملف 6 تكملة: `llm_engine.py` — التوليد المحلي (تكملة)

```python
        # تكملة _generate_local بعد apply_chat_template...

        inputs = self.tokenizer_local(text, return_tensors="pt")
        # سطر 73: ⭐ تحويل النص لـ tensors (مصفوفات أرقام)
        # return_tensors="pt" = بتنسيق PyTorch
        # inputs = {"input_ids": tensor([1534, 892, 2341, ...]), "attention_mask": ...}

        with torch.no_grad():
            # سطر 75: ⭐ إيقاف حساب التدرجات (gradients)
            # التدرجات مطلوبة للتدريب فقط
            # عند الاستخدام (inference) نوقفها = توفير ذاكرة + سرعة

            outputs = self.model_local.generate(
                **inputs,
                # سطر 77: ⭐ فك تعبئة القاموس inputs
                # لو inputs = {"input_ids": [...], "attention_mask": [...]}
                # يصير كأنك كتبت: generate(input_ids=[...], attention_mask=[...])

                max_new_tokens=config.MAX_OUTPUT_TOKENS,
                # سطر 78: أقصى عدد tokens جديدة = 512

                temperature=config.TEMPERATURE,
                # سطر 79: درجة الإبداع = 0.7
            )
            # سطر 76-80: ⭐⭐ التوليد الفعلي!
            # النموذج يتنبأ بالكلمة التالية... ثم التالية... حتى ينتهي

        new_tokens = outputs[0][inputs["input_ids"].shape[-1]:]
        # سطر 82: ⭐ استخراج الكلمات الجديدة فقط
        # outputs يحتوي كل شيء (المدخلات + المخرجات)
        # نقطع من نهاية المدخلات فصاعداً = الرد فقط
        # inputs["input_ids"].shape[-1] = طول المدخلات

        return self.tokenizer_local.decode(new_tokens, skip_special_tokens=True).strip()
        # سطر 83: ⭐ تحويل الأرقام لنص مقروء
        # [8293, 1872, 3341] ← "الذكاء الاصطناعي هو..."
        # skip_special_tokens=True = تجاهل الرموز الخاصة مثل <|end|>
        # .strip() = إزالة المسافات الزائدة
```

### 🎯 أسئلة متوقعة على llm_engine.py:

| السؤال | الإجابة |
|--------|---------|
| ما هو Tokenizer؟ | يحول النص البشري لأرقام (tokens) يفهمها النموذج، والعكس |
| ما هو CausalLM؟ | نموذج لغوي سببي — يتنبأ بالكلمة التالية بناءً على كل الكلمات السابقة |
| ما معنى torch.no_grad()؟ | إيقاف حساب التدرجات (للتدريب فقط) = توفير ذاكرة وسرعة |
| ما معنى **inputs؟ | فك تعبئة القاموس وتمرير محتوياته كمعاملات منفصلة للدالة |
| ما معنى eval()؟ | وضع التقييم/الاستنتاج — إيقاف تقنيات التدريب مثل Dropout |
| ما الفرق بين Gemini والمحلي؟ | Gemini أقوى لكن يحتاج إنترنت ومفتاح API. المحلي يعمل بدون إنترنت لكن أضعف |
| ليش history[-10:]؟ | نأخذ آخر 10 رسائل فقط لتقليل حجم المدخلات (النموذج له حد أقصى) |

---

## 📁 الملف 7: `reasoning_engine.py` — محرك الاستنتاج (95 سطر) ⭐⭐⭐⭐

> **الهدف:** "العقل المفكر" — يجمع RAG + LLM + تقنيات الاستنتاج.
> **هذا الملف يحتوي على Chain-of-Thought و Self-Reflection!**

```python
"""                                          # سطر 1-4
محرك الاستنتاج — سلسلة الأفكار (CoT) + النقد الذاتي (Self-Reflection)
يجعل النموذج يفكر بعمق قبل الإجابة ثم يراجع نفسه.
"""


class ReasoningEngine:                       # سطر 7
    """يضيف طبقات الذكاء: التفكير العميق والمراجعة الذاتية"""

    # ========== بروميتات النظام ==========    # سطر 10
    # البروميتات = التعليمات المرسلة للنموذج (تحدد شخصيته وسلوكه)

    SYSTEM_PROMPT_BASE = """أنت "آيا"، مساعد ذكي متقدم ناطق بالعربية.
صفاتك:
- تفكر بعمق وتحلل الأسئلة قبل الإجابة
- تستخدم المعلومات المتاحة بدقة ولا تختلق حقائق
- تقدم إجابات شاملة ومنظمة
- تعترف بصراحة عندما لا تعرف الإجابة"""
    # سطر 12-17: ⭐ البروميت الأساسي — يحدد شخصية البوت
    # هذا النص يُرسل مع كل سؤال كتعليمات "خلفية"
```

### ⭐ بروميت سلسلة الأفكار (Chain-of-Thought):
```python
    COT_PROMPT = """عند تلقي سؤال معقد، فكّر خطوة بخطوة:
1. حدد ما يسأل عنه المستخدم بالضبط
2. رتب المعلومات المتوفرة
3. استنتج الإجابة بشكل منطقي
4. قدم إجابة واضحة ومنظمة

{rag_context}"""
    # سطر 19-25: ⭐⭐ بروميت CoT
    # يطلب من النموذج أن يفكر خطوة بخطوة!
    # {rag_context} = مكان يُملأ لاحقاً بنتائج RAG
```

### ⭐ بروميت المراجعة الذاتية (Self-Reflection):
```python
    REFLECTION_PROMPT = """راجع إجابتك التالية وحسّنها إذا لزم الأمر:
- هل هي دقيقة وصحيحة؟
- هل هي شاملة وكافية؟
- هل هي واضحة ومفهومة؟

السؤال الأصلي: {question}
إجابتك الأولية: {answer}

إذا كانت الإجابة جيدة، أعدها كما هي.
إذا وجدت ما يمكن تحسينه، قدم النسخة المحسنة مباشرة:"""
    # سطر 27-35: ⭐⭐ بروميت المراجعة الذاتية
    # يُرسل الإجابة الأولى للنموذج مرة ثانية ويطلب منه مراجعتها!
    # {question} و {answer} = يُملأن لاحقاً
```

### المُنشئ:
```python
    def __init__(self, llm_engine, rag_engine=None):  # سطر 37
        self.llm = llm_engine                # سطر 38: ⭐ حفظ مرجع لمحرك اللغة
        self.rag = rag_engine                # سطر 39: حفظ مرجع لمحرك RAG
        self.conversation_history = []       # سطر 40: سجل المحادثة (قائمة فارغة)
        # يتم في app.py:
        # brain = ReasoningEngine(llm, rag)
        # لذا self.llm = كائن LLMEngine و self.rag = كائن RAGEngine
```

### ⭐⭐⭐ الدالة الرئيسية — خط الأنابيب الكامل:
```python
    def think_and_respond(self, user_message: str,
                          use_reflection: bool = True) -> dict:
        # سطر 42: ⭐⭐⭐ الدالة الأهم في كل المشروع!
        # المعالجة الكاملة: RAG ← CoT ← توليد ← مراجعة ذاتية
        #
        # user_message = سؤال المستخدم
        # use_reflection = هل نراجع الإجابة؟
        # ترجع dict (قاموس) فيه: answer, rag_context, had_reflection

        result = {"answer": "", "rag_context": "", "had_reflection": False}
        # سطر 49: تهيئة النتيجة بقيم افتراضية
```

#### الخطوة 1: استرجاع من RAG
```python
        # الخطوة 1: استرجاع السياق من RAG
        rag_context = ""                     # سطر 52
        if self.rag and self.rag.index.ntotal > 0:
            # سطر 53: لو RAG موجود والفهرس مش فاضي
            rag_context = self.rag.get_context(user_message)
            # سطر 54: ⭐ ابحث عن معلومات ذات صلة بالسؤال!
            # مثلاً لو السؤال "ما هو الذكاء الاصطناعي"
            # يرجع: "[1] الذكاء الاصطناعي هو فرع من... [2] ..."
            result["rag_context"] = rag_context  # سطر 55
```

#### الخطوة 2: بناء البروميت مع CoT
```python
        # الخطوة 2: بناء البروميت مع CoT
        rag_section = ""                     # سطر 58
        if rag_context:                      # سطر 59: لو في نتائج RAG
            rag_section = f"\n\nالمعلومات المسترجعة من قاعدة المعرفة:\n{rag_context}\n\nاستخدم هذه المعلومات في إجابتك إن كانت ذات صلة."
            # سطر 60: ⭐ أضف نتائج RAG للبروميت

        system = self.SYSTEM_PROMPT_BASE + "\n\n" + self.COT_PROMPT.format(rag_context=rag_section)
        # سطر 62: ⭐⭐ دمج كل شيء:
        # شخصية البوت + تعليمات التفكير خطوة بخطوة + نتائج RAG
        # .format(rag_context=...) = استبدال {rag_context} بالقيمة الفعلية
```

#### الخطوة 3: التوليد الأولي
```python
        # الخطوة 3: التوليد الأولي
        initial_answer = self.llm.generate(system, user_message, self.conversation_history)
        # سطر 65: ⭐ أرسل كل شيء للنموذج واحصل على إجابة أولية
        # system = التعليمات + سياق RAG
        # user_message = سؤال المستخدم
        # conversation_history = المحادثة السابقة
```

#### الخطوة 4: المراجعة الذاتية (Self-Reflection)
```python
        # الخطوة 4: المراجعة الذاتية
        final_answer = initial_answer        # سطر 68: مبدئياً = الإجابة الأولية

        if use_reflection and len(initial_answer) > 100:
            # سطر 69: ⭐ المراجعة فقط لو:
            # 1) use_reflection = True (الرسالة > 30 حرف)
            # 2) الإجابة الأولية > 100 حرف (تستحق المراجعة)

            reflection_prompt = self.REFLECTION_PROMPT.format(
                question=user_message, answer=initial_answer
            )
            # سطر 70-72: بناء بروميت المراجعة
            # نعبئ {question} و {answer} بالقيم الحقيقية

            improved = self.llm.generate(
                "أنت مراجع دقيق. مهمتك تحسين الإجابات.",
                reflection_prompt,
            )
            # سطر 73-76: ⭐⭐ إرسال الإجابة للنموذج مرة ثانية!
            # هذه المرة بدور "مراجع" وليس "مجيب"
            # يراجع: هل الإجابة دقيقة؟ شاملة؟ واضحة؟

            if improved and len(improved) > 20:
                # سطر 77: لو المراجعة أنتجت نص معقول
                final_answer = improved      # سطر 78: استخدم النسخة المحسنة
                result["had_reflection"] = True  # سطر 79: سجّل أن المراجعة حدثت
```

#### تحديث السجل:
```python
        # تحديث سجل المحادثة
        self.conversation_history.append({"role": "user", "content": user_message})
        # سطر 82: أضف رسالة المستخدم للسجل

        self.conversation_history.append({"role": "assistant", "content": final_answer})
        # سطر 83: أضف رد البوت للسجل

        if len(self.conversation_history) > 20:
            self.conversation_history = self.conversation_history[-20:]
            # سطر 86-87: ⭐ لو السجل أكثر من 20 رسالة
            # احتفظ بآخر 20 فقط (لتقليل حجم المدخلات)
            # [-20:] = آخر 20 عنصر (Slicing)

        result["answer"] = final_answer      # سطر 89
        return result                        # سطر 90: إرجاع النتيجة الكاملة
```

```python
    def clear_history(self):                 # سطر 92: مسح السجل
        self.conversation_history = []       # سطر 94: قائمة فارغة جديدة
```

### 🎯 أسئلة متوقعة على reasoning_engine.py:

| السؤال | الإجابة |
|--------|---------|
| ما هو Chain-of-Thought (CoT)؟ | تقنية تطلب من النموذج التفكير خطوة بخطوة قبل الإجابة — تحسن الدقة والمنطقية |
| ما هو Self-Reflection؟ | إرسال الإجابة الأولية للنموذج مرة ثانية ليراجعها ويحسنها |
| ما هو System Prompt؟ | تعليمات خلفية تحدد شخصية وسلوك البوت — تُرسل مع كل سؤال |
| كيف يعمل خط الأنابيب؟ | 1) RAG يبحث عن معلومات 2) CoT يبني تعليمات التفكير 3) LLM يولد الإجابة 4) المراجعة تحسنها |
| ليش المراجعة بشروط؟ | لأنها تستدعي النموذج مرة ثانية = ضعف الوقت. نستخدمها فقط للأسئلة المعقدة |
| ليش نحتفظ بآخر 20 رسالة فقط؟ | النموذج له حد أقصى للمدخلات، وكثرة الرسائل تبطئ المعالجة |
| ما معنى .format()؟ | استبدال العناصر النائبة {xxx} في النص بقيم فعلية |

---

## 📁 الملف 8: `ui/index.html` — الواجهة الأمامية (161 سطر) ⭐⭐

> **الهدف:** واجهة المحادثة التي يراها المستخدم في المتصفح.
> **التقنية:** HTML + CSS + JavaScript (فانيلا — بدون أُطر).

### الهيكل العام:
```
index.html
├── <style> — التصميم (CSS)
│   ├── الألوان والخلفيات (Dark Mode)
│   ├── الشريط الجانبي (صورة البوت + شارات)
│   ├── منطقة المحادثة
│   ├── أنيميشن الكتابة (Typing)
│   └── شريط الإدخال
├── <body> — المحتوى (HTML)
│   ├── الشريط الجانبي
│   └── منطقة المحادثة
│       ├── الرسائل
│       ├── مؤشر الكتابة
│       └── حقل الإدخال
└── <script> — المنطق (JavaScript)
    ├── addMsg() — إضافة رسالة
    ├── send() — إرسال للخادم
    └── clearBtn — مسح المحادثة
```

### أهم أجزاء JavaScript:
```javascript
const API = "http://localhost:5000/api";     // سطر 101: عنوان الخادم
const messagesEl = document.getElementById("messages");  // سطر 102
const inputEl = document.getElementById("input");        // سطر 103

function addMsg(text, sender, meta = "") {   // سطر 108: إضافة رسالة للشاشة
    const div = document.createElement("div");
    div.className = `msg ${sender}`;         // "msg user" أو "msg bot"
    div.textContent = text;
    if (meta) {  // لو في معلومات إضافية (RAG, Reflection)
        const m = document.createElement("div");
        m.className = "meta";
        m.textContent = meta;                // "📚 RAG 🔍 مراجعة ذاتية"
        div.appendChild(m);
    }
    messagesEl.appendChild(div);
    messagesEl.scrollTop = messagesEl.scrollHeight;  // تمرير للأسفل
}

async function send() {                      // سطر 122: ⭐ إرسال الرسالة
    const text = inputEl.value.trim();
    if (!text) return;
    inputEl.value = "";
    addMsg(text, "user");                    // عرض رسالة المستخدم

    typingEl.style.display = "block";        // إظهار مؤشر الكتابة ...

    try {
        const res = await fetch(`${API}/chat`, {  // ⭐ إرسال للخادم
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message: text }),  // الرسالة كـ JSON
        });
        const data = await res.json();       // استقبال الرد

        typingEl.style.display = "none";     // إخفاء مؤشر الكتابة

        let meta = "";
        if (data.rag_used) meta += "📚 RAG ";
        if (data.reflection_used) meta += "🔍 مراجعة ذاتية";
        addMsg(data.answer, "bot", meta);    // عرض رد البوت
    } catch (e) {
        addMsg("⚠️ تعذر الاتصال بالخادم.", "bot");  // خطأ اتصال
    }
}
```

### 🎯 أسئلة متوقعة:

| السؤال | الإجابة |
|--------|---------|
| كيف تتواصل الواجهة مع الخادم؟ | عبر fetch API — ترسل POST لـ /api/chat وتستقبل JSON |
| ما معنى async/await؟ | برمجة غير متزامنة — الواجهة لا تتجمد أثناء انتظار الرد |
| ما معنى direction: rtl؟ | Right-to-Left — اتجاه من اليمين لليسار للغة العربية |

---

## 🔗 كيف تتصل كل القطع ببعض؟

```mermaid
sequenceDiagram
    participant U as 👤 المستخدم
    participant UI as 🌐 index.html
    participant App as ⚙️ app.py
    participant Brain as 🧠 reasoning_engine
    participant RAG as 📚 rag_engine
    participant LLM as 🤖 llm_engine

    U->>UI: يكتب سؤال ويضغط إرسال
    UI->>App: POST /api/chat {"message": "..."}
    App->>Brain: brain.think_and_respond(message)

    Note over Brain: الخطوة 1: RAG
    Brain->>RAG: rag.get_context(message)
    RAG->>RAG: encode("query: ...") ← تحويل لمتجه
    RAG->>RAG: faiss.search() ← بحث في الفهرس
    RAG-->>Brain: "[1] معلومة... [2] معلومة..."

    Note over Brain: الخطوة 2: بناء البروميت
    Brain->>Brain: system + CoT + RAG context

    Note over Brain: الخطوة 3: التوليد
    Brain->>LLM: llm.generate(system, message, history)
    LLM->>LLM: tokenize ← encode ← generate ← decode
    LLM-->>Brain: "الإجابة الأولية..."

    Note over Brain: الخطوة 4: المراجعة الذاتية
    Brain->>LLM: llm.generate("راجع هذه الإجابة...")
    LLM-->>Brain: "الإجابة المحسنة..."

    Brain-->>App: {"answer": "...", "rag_context": "...", "had_reflection": true}
    App-->>UI: JSON response
    UI-->>U: عرض الإجابة مع شارات (📚 RAG 🔍 مراجعة)
```

---

## 📊 ملخص كل الملفات في نظرة واحدة

| الملف | الدور | عدد الأسطر | أهم مفهوم فيه |
|-------|-------|----------|-------------|
| `config.py` | الإعدادات المركزية | 26 | TEMPERATURE, CHUNK_SIZE |
| `simple_bot.py` | البوت القديم (Rule-Based) | 59 | if/elif مطابقة كلمات |
| `app.py` | الخادم (Flask API) | 79 | Routes, JSON, HTTP |
| `ingest.py` | تغذية قاعدة المعرفة | 58 | تقسيم النصوص وتخزينها |
| `rag_engine.py` | البحث الدلالي | 103 | Embeddings, FAISS, Vectors |
| `llm_engine.py` | توليد النصوص | 84 | Tokenizer, Generate, Model |
| `reasoning_engine.py` | التفكير والمراجعة | 95 | CoT, Self-Reflection, Pipeline |
| `ui/index.html` | واجهة المستخدم | 161 | fetch API, DOM |

> [!TIP]
> **الآن تقدر تقرأ أي سطر في المشروع وتعرف ايش يسوي!**
> اقرأ الملفات بالترتيب: config ← simple_bot ← app ← ingest ← rag_engine ← llm_engine ← reasoning_engine
