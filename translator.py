import sign_language_translator as slt
from googletrans import Translator


def translate_to_urdu(text):
    translator = Translator()
    translation = translator.translate(text, src='en', dest='ur')
    return translation.text

english_text = "Hi, how are you doing"
urdu_text = translate_to_urdu(english_text)


# The core model of the project (rule-based text-to-sign translator)
# which enables us to generate synthetic training datasets

model = slt.models.ConcatenativeSynthesis(
   text_language="urdu", sign_language="pk-sl", sign_format="video" )

text = "یہ بہت اچھا ہے۔" # "This very good is."
sign = model.translate(urdu_text) # tokenize, map, download & concatenate
sign.show()

'''
model.text_language = slt.TextLanguageCodes.HINDI     # slt.languages.text.English()
model.sign_format = slt.SignFormatCodes.LANDMARKS
model.sign_embedding_model = "mediapipe-world"

sign_2 = model.translate("कैसे हैं आप?") # "How are you?"
sign_2.save("how-are-you.csv", overwrite=True)
sign_2.save_animation("how-are-you.gif", overwrite=True)
'''
