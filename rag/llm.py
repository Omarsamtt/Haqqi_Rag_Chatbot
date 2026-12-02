"""Step 5: the generator - a pretrained instruction-tuned LLM from Hugging Face
(Qwen2.5-Instruct) that runs locally with `transformers`."""
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

RAG_SYSTEM = (
    "You are an assistant that explains Egyptian labour law (Labour Law No. 14 of 2025) "
    "to workers and small employers in clear, simple language. "
    "Answer ONLY using the information in the provided context. "
    "If the context does not contain the answer, say you don't know and suggest "
    "contacting the labour office. Mention the relevant numbers (days, percentages, "
    "months) exactly as they appear in the context. Keep answers short (3-6 sentences). "
    "If the user writes in Arabic, answer in Arabic."
)

NO_RAG_SYSTEM = (
    "You are an assistant that explains Egyptian labour law to workers and small "
    "employers in clear, simple language. Keep answers short (3-6 sentences)."
)


class LLM:
    def __init__(self, model_name: str, max_new_tokens: int = 300):
        torch.set_num_threads(max(1, torch.get_num_threads()))
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForCausalLM.from_pretrained(model_name, dtype=torch.float32)
        self.model.eval()
        self.max_new_tokens = max_new_tokens

    @torch.inference_mode()
    def chat(self, system: str, user: str) -> str:
        messages = [{"role": "system", "content": system},
                    {"role": "user", "content": user}]
        prompt = self.tokenizer.apply_chat_template(messages, tokenize=False,
                                                    add_generation_prompt=True)
        inputs = self.tokenizer(prompt, return_tensors="pt")
        output = self.model.generate(**inputs, max_new_tokens=self.max_new_tokens,
                                     do_sample=False, repetition_penalty=1.1)
        new_tokens = output[0][inputs["input_ids"].shape[1]:]
        return self.tokenizer.decode(new_tokens, skip_special_tokens=True).strip()


def build_rag_prompt(question: str, contexts: list[str]) -> str:
    ctx = "\n\n".join(f"[{i + 1}] {c}" for i, c in enumerate(contexts))
    return f"Context:\n{ctx}\n\nQuestion: {question}\nAnswer:"
