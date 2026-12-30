import string
import re


class Text:
	def __init__(self, text):
		self.text = text

	# Count how many times a word appears
	def word_frequency(self, word):
		words = self.text.lower().split()
		count = words.count(word.lower())

		if count == 0:
			return None

		return count

	# Find the most common word
	def most_common_word(self):
		words = self.text.lower().split()

		if not words:
			return None

		frequency = {}

		for word in words:
			frequency[word] = frequency.get(word, 0) + 1

		return max(frequency, key=frequency.get)

	# Return unique words
	def unique_words(self):
		words = self.text.lower().split()
		unique = set(words)

		return sorted(unique)

	# Read text from a file
	@classmethod
	def from_file(cls, file_path):
		with open(file_path, "r", encoding="utf-8") as file:
			content = file.read()

		return cls(content)


class TextModification(Text):
	# Remove punctuation
	def remove_punctuation(self):
		self.text = self.text.translate(
			str.maketrans("", "", string.punctuation)
		)

		return self.text

	# Remove common English stop words
	def remove_stop_words(self):
		stop_words = {
			"a", "an", "the", "is", "are", "am",
			"and", "or", "but", "in", "on", "at",
			"to", "of", "for", "with", "from",
			"by", "as", "it", "this", "that",
			"these", "those", "was", "were",
			"be", "been", "being", "have", "has",
			"had", "do", "does", "did", "i",
			"you", "he", "she", "we", "they",
			"my", "your", "his", "her", "our",
			"their", "me", "him", "them"
		}

		words = self.text.split()
		filtered_words = [
			word for word in words
			if word.lower() not in stop_words
		]

		self.text = " ".join(filtered_words)

		return self.text

	# Remove special characters
	def remove_special_characters(self):
		self.text = re.sub(r"[^a-zA-Z0-9\s]", "", self.text)

		return self.text


if __name__ == "__main__":
	sample_text = "Python is great. Python is easy. Python is powerful!"

	text = Text(sample_text)
	print("Word frequency:", text.word_frequency("Python"))
	print("Most common word:", text.most_common_word())
	print("Unique words:", text.unique_words())

	modified_text = TextModification(sample_text)
	print("\nOriginal text:")
	print(modified_text.text)

	print("\nWithout punctuation:")
	print(modified_text.remove_punctuation())

	print("\nWithout stop words:")
	print(modified_text.remove_stop_words())

	print("\nWithout special characters:")
	print(modified_text.remove_special_characters())
