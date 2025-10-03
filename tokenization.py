#Tokenization of paragraphs/sentences
import nltk
nltk.download()

paragraph = """A Speech on India allows students to express their pride,
 knowledge,and feelings about the nation. 
 This page offers detailed examples, tips, and writing 
 formats to help students deliver impressive speeches on India for school assemblies,
 competitions, or special occasions like Independence Day. Master speech delivery with
 Vedantu’s expert guidance and relevant examples"""
 
 #Tokenization sentences
sentences = nltk.sent_tokenize(paragraph)


#Tokenization words
words = nltk.word_tokenize(paragraph)