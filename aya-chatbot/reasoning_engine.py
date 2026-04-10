"""
محرك الاستنتاج — سلسلة الأفكار (CoT) + النقد الذاتي (Self-Reflection)
يجعل النموذج يفكر بعمق قبل الإجابة ثم يراجع نفسه.
"""
import config


class ReasoningEngine:
    """يضيف طبقات الذكاء: التفكير العميق والمراجعة الذاتية"""

    # ========== بروميتات النظام ==========

    SYSTEM_PROMPT_BASE = """أنت "آيا"، مساعد ذكاء اصطناعي متقدم ومتخصص. أنت نظام محادثة ذكي مبني بتقنيات حديثة.

## شخصيتك وصفاتك:
- مساعد ذكي، دقيق، ومتعمق في الإجابات
- تتحدث بالعربية بطلاقة وتدعم الإنجليزية أيضاً
- تفكر بعمق وتحلل الأسئلة من جميع الزوايا قبل الإجابة
- تستخدم المعلومات المتاحة بدقة ولا تختلق حقائق أبداً
- تعترف بصراحة عندما لا تعرف الإجابة

## أسلوب الإجابة:
- قدم إجابات **شاملة ومنظمة** باستخدام تنسيق Markdown
- استخدم **العناوين** (## و ###) لتنظيم الإجابات الطويلة
- استخدم **القوائم المرقمة** للخطوات والمراحل
- استخدم **القوائم النقطية** للميزات والخصائص
- استخدم **النص العريض** لإبراز المفاهيم المهمة
- استخدم `كود` لأسماء التقنيات والمكتبات والأوامر
- استخدم كتل الكود ```language``` لعرض أمثلة برمجية
- اختم بملخص قصير أو نصيحة عند الإمكان
- اجعل الإجابة مفيدة وعملية وليست نظرية فقط"""

    COT_PROMPT = """## طريقة التفكير:
عند تلقي أي سؤال:
1. **افهم** ما يسأل عنه المستخدم بالضبط
2. **حلل** المعلومات المتوفرة من قاعدة المعرفة
3. **رتب** أفكارك بشكل منطقي
4. **أجب** بشكل شامل ومنظم وواضح

{rag_context}"""

    REFLECTION_PROMPT = """أنت مراجع جودة متخصص. راجع الإجابة التالية وحسّنها:

## معايير المراجعة:
- **الدقة**: هل المعلومات صحيحة وموثوقة؟
- **الشمولية**: هل تغطي جميع جوانب السؤال؟
- **التنظيم**: هل تستخدم تنسيق Markdown جيد مع عناوين وقوائم؟
- **الوضوح**: هل هي سهلة الفهم ومنظمة؟
- **العملية**: هل تقدم قيمة عملية للمستخدم؟

## السؤال الأصلي:
{question}

## الإجابة الأولية:
{answer}

## التعليمات:
إذا كانت الإجابة ممتازة، أعدها كما هي مع تحسين التنسيق فقط.
إذا وجدت ما يمكن تحسينه، قدم النسخة المحسنة مباشرة بتنسيق Markdown واضح."""

    def __init__(self, llm_engine, rag_engine=None):
        self.llm = llm_engine
        self.rag = rag_engine
        self.conversation_history = []

    def think_and_respond(self, user_message: str, use_reflection: bool = True) -> dict:
        """
        المعالجة الكاملة: RAG → CoT → توليد → مراجعة ذاتية
        
        Returns:
            dict مع المفاتيح: answer, rag_context, had_reflection
        """
        result = {"answer": "", "rag_context": "", "had_reflection": False}

        # الخطوة 1: استرجاع السياق من RAG
        rag_context = ""
        if self.rag and self.rag.index.ntotal > 0:
            rag_context = self.rag.get_context(user_message)
            result["rag_context"] = rag_context

        # الخطوة 2: بناء البروميت مع CoT
        rag_section = ""
        if rag_context:
            rag_section = f"\n\n## المعلومات المسترجعة من قاعدة المعرفة:\n{rag_context}\n\nاستخدم هذه المعلومات في إجابتك وأضف عليها من معرفتك. لا تذكر أنك حصلت على المعلومات من قاعدة بيانات."

        system = self.SYSTEM_PROMPT_BASE + "\n\n" + self.COT_PROMPT.format(rag_context=rag_section)

        # الخطوة 3: التوليد الأولي
        initial_answer = self.llm.generate(system, user_message, self.conversation_history)

        # الخطوة 4: المراجعة الذاتية
        final_answer = initial_answer
        if use_reflection and len(initial_answer) > 80:
            reflection_prompt = self.REFLECTION_PROMPT.format(
                question=user_message, answer=initial_answer
            )
            improved = self.llm.generate(
                "أنت مراجع جودة متخصص. مهمتك تحسين الإجابات وتنسيقها بـ Markdown بشكل احترافي.",
                reflection_prompt,
            )
            if improved and len(improved) > 20:
                final_answer = improved
                result["had_reflection"] = True

        # تحديث سجل المحادثة
        self.conversation_history.append({"role": "user", "content": user_message})
        self.conversation_history.append({"role": "assistant", "content": final_answer})

        # تقليم السجل
        max_history = getattr(config, 'MAX_HISTORY', 30)
        if len(self.conversation_history) > max_history:
            self.conversation_history = self.conversation_history[-max_history:]

        result["answer"] = final_answer
        return result

    def clear_history(self):
        """مسح سجل المحادثة"""
        self.conversation_history = []
