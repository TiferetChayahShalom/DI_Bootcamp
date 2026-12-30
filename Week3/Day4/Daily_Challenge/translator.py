from googletrans import Translator

french_words = ["Bonjour", "Au revoir", "Bienvenue", "A bientôt"]

translator = Translator()

translated_words = {}

for word in french_words:
    translation = translator.translate(word, src="fr", dest="en")
    translated_words[word] = translation.text

print(translated_words)