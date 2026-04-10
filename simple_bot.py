import time
 
try:
    import gradio as gr
except ImportError:
    import subprocess
    import sys
    print("جاري تثبيت مكتبة بيئة العمل (Gradio)... الرجاء الانتظار بضع لحظات.")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "gradio"])
    import gradio as gr

def bot_response(message, history):
    lower_input = message.lower()
    
    # إذا كانت هذه أول رسالة، يمكننا الترحيب بالمستخدم
    if len(history) == 0:
        if 'اسم' in lower_input or 'مين' in lower_input:
             return "أنا روبوت المساعد. كيف يمكنني مساعدتك؟"
        return f"أهلاً بك! كيف يمكنني مساعدتك اليوم يا صديقي؟"

    if lower_input in ['خروج', 'سلام', 'إلى اللقاء', 'exit', 'quit']:
        return "إلى اللقاء! أتمنى لك يوماً سعيداً."
    elif 'مرحبا' in lower_input or 'هلا' in lower_input or 'hello' in lower_input:
        return "أهلاً بك! كيف حالك؟"
    elif 'كيف حالك' in lower_input or 'شلونك' in lower_input:
        return "أنا مجرد برنامج حاسوبي، لكني بأفضل حال! شكراً لسؤالك. وأنت؟"
    elif 'الحمد لله' in lower_input or 'بخير' in lower_input or 'تمام' in lower_input:
        return "الحمد لله، دائماً إن شاء الله."
    elif 'اسمك' in lower_input or 'مين أنت' in lower_input:
        return "أنا روبوت ذكي تم برمجتي بلغة بايثون."
    elif 'بايثون' in lower_input or 'python' in lower_input:
        return "بايثون لغة رائعة وقوية جداً، خاصة في مجال الذكاء الاصطناعي!"
    elif 'وقت' in lower_input or 'الساعة' in lower_input:
        current_time = time.strftime("%H:%M:%S")
        return f"الساعة الآن هي {current_time}."
    else:
        return "عذراً، لم أفهم ما تعنيه تماماً. هل يمكنك التوضيح أكثر؟"

# إضافة CSS لدعم اللغة العربية من اليمين لليسار
custom_css = """
.gradio-container {
    direction: rtl;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}
"""

with gr.Blocks(title="الروبوت المساعد") as demo:
    gr.Markdown("# الروبوت المساعد\nأهلاً بك! اكتب أي رسالة للبدء (مثلاً: مرحبا، كم الساعة، حدثني عن بايثون)")
    
    chat = gr.ChatInterface(
         fn=bot_response,
         examples=["مرحبا", "كيف حالك؟", "كم الساعة؟", "ما هو بايثون؟"],
    )

if __name__ == "__main__":
    # Inbrowser=True ensures it pops up in the user's browser automatically
    print("البرنامج قيد التشغيل... سيتم فتح الواجهة في متصفحك تلقائياً.")
    demo.launch(inbrowser=True, css=custom_css)
