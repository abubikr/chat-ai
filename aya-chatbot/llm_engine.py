"""
محرك النموذج اللغوي — يدعم Gemini API و Qwen2.5 المحلي
"""
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
import google.generativeai as genai
import config


class LLMEngine:
    """المحرك اللغوي الذكي — يدعم Gemini مع fallback محلي"""

    def __init__(self):
        self.use_gemini = config.USE_GEMINI and config.GEMINI_API_KEY
        self.model_local = None
        self.tokenizer_local = None
        
        if self.use_gemini:
            print("[*] Initializing Gemini Engine...")
            genai.configure(api_key=config.GEMINI_API_KEY)
            self.model_gemini = genai.GenerativeModel('gemini-1.5-flash')
            print("[OK] Gemini ready!")
        else:
            self._load_local_model()

    def _load_local_model(self):
        """تحميل النموذج المحلي في حال عدم استخدام Gemini"""
        model_name = config.LOCAL_MODEL
        print(f"[*] Loading local model: {model_name}")
        self.tokenizer_local = AutoTokenizer.from_pretrained(
            model_name, trust_remote_code=True
        )
        self.model_local = AutoModelForCausalLM.from_pretrained(
            model_name,
            torch_dtype=torch.float32,
            device_map="cpu",
            trust_remote_code=True,
        )
        self.model_local.eval()
        print("[OK] Local LLM Engine ready!")

    def generate(self, system_prompt: str, user_message: str, history: list | None = None) -> str:
        """توليد إجابة باستخدام المحرك النشط"""
        if self.use_gemini:
            return self._generate_gemini(system_prompt, user_message, history)
        else:
            return self._generate_local(system_prompt, user_message, history)

    def _generate_gemini(self, system, user, history):
        """التوليد عبر Gemini API"""
        # تحويل التاريخ لتنسيق Gemini
        gemini_history = []
        if history:
            for m in history:
                role = "user" if m["role"] == "user" else "model"
                gemini_history.append({"role": role, "parts": [m["content"]]})
        
        chat = self.model_gemini.start_chat(history=gemini_history)
        full_prompt = f"{system}\n\nالمستخدم: {user}"
        response = chat.send_message(full_prompt)
        return response.text.strip()

    def _generate_local(self, system, user, history):
        """التوليد عبر النموذج المحلي"""
        messages = [{"role": "system", "content": system}]
        if history:
            messages.extend(history[-10:])
        messages.append({"role": "user", "content": user})

        text = self.tokenizer_local.apply_chat_template(
            messages, tokenize=False, add_generation_prompt=True
        )
        inputs = self.tokenizer_local(text, return_tensors="pt")

        with torch.no_grad():
            outputs = self.model_local.generate(
                **inputs,
                max_new_tokens=config.MAX_OUTPUT_TOKENS,
                temperature=config.TEMPERATURE,
            )

        new_tokens = outputs[0][inputs["input_ids"].shape[-1]:]
        return self.tokenizer_local.decode(new_tokens, skip_special_tokens=True).strip()
