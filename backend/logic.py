import json
from deep_translator import GoogleTranslator

# load dataset
with open("dataset/legal_data.json", "r", encoding="utf-8") as file:
    data = json.load(file)


def detect_language(text):

    # Tamil unicode
    if any('\u0B80' <= c <= '\u0BFF' for c in text):
        return "ta"

    # Hindi unicode
    if any('\u0900' <= c <= '\u097F' for c in text):
        return "hi"

    return "en"


def get_answer(user_question):

    lang = detect_language(user_question)

    # translate question to English
    if lang != "en":
        translated_question = GoogleTranslator(source=lang, target='en').translate(user_question)
    else:
        translated_question = user_question

    translated_question = translated_question.lower()

    # remove common words
    ignore_words = ["how", "can", "i", "the", "a", "is", "to", "do"]

    user_words = [word for word in translated_question.split() if word not in ignore_words]

    for item in data:

        dataset_question = item["question"].lower()

        match_count = 0

        for word in user_words:
            if word in dataset_question:
                match_count += 1

        # if at least 1 strong keyword matches
        if match_count >= 1:

            answer = item["answer"]
            steps = item["steps"]
            source = item["source"]

            # translate answer & steps
            if lang != "en":
                answer = GoogleTranslator(source='en', target=lang).translate(answer)
                steps = [GoogleTranslator(source='en', target=lang).translate(step) for step in steps]

            result = answer + "<br><br><b>Steps:</b><br>"

            for step in steps:
                result += "• " + step + "<br>"

            result += "<br><b>Source:</b> " + source

            return result

    # default message
    msg = "Sorry, I couldn't find an answer. Please rephrase your question."

    if lang == "ta":
        msg = "மன்னிக்கவும், உங்கள் கேள்விக்கு பதில் கிடைக்கவில்லை. தயவுசெய்து வேறு விதமாக கேளுங்கள்."

    if lang == "hi":
        msg = "माफ़ कीजिए, आपके प्रश्न का उत्तर नहीं मिला। कृपया प्रश्न को दूसरे तरीके से पूछें।"

    return msg