from summarizer_model import summarize_text

text = """
Artificial Intelligence is transforming industries across the world.
It is widely used in healthcare, finance, education, and automation.
AI systems can learn from data, identify patterns, and make decisions
with minimal human intervention.
"""

result = summarize_text(text)

print("Summary:")
print(result)