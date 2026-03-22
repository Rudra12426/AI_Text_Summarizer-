from transformers import pipeline

summarizer = pipeline("summarization", model="facebook/bart-large-cnn",device=-1)

def summarize_text(text):

    # 🔥 LIMIT TEXT LENGTH (VERY IMPORTANT)
    text = text[:1000]   # keep only first 1000 characters

    if len(text.strip()) < 50:
        return "Please enter a longer text to summarize."

    summary = summarizer(
        text,
        max_length=100,
        min_length=30,
        do_sample=False
    )

    return summary[0]['summary_text']