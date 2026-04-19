from transformers import T5Tokenizer, T5ForConditionalGeneration

model = T5ForConditionalGeneration.from_pretrained("translator_model")
tokenizer = T5Tokenizer.from_pretrained("translator_model")

while True:
    text = input("Enter English: ")

    input_text = f"translate English to Konkani: {text}"

    inputs = tokenizer(input_text, return_tensors="pt")
    outputs = model.generate(**inputs, max_length=50)

    result = tokenizer.decode(outputs[0], skip_special_tokens=True)

    print("Konkani:", result)