
# Julius Caesar Act 4, Scene 3, 218–224
brutus_speech = "There is a tide in the affairs of men \nWhich, taken at the flood, leads on to fortune; \nOmitted, all the voyage of their life \nIs bound in shallows and in miseries. \nOn such a full sea are we now afloat, \nAnd we must take the current when it serves, \nOr lose our ventures."

# print out the text of this speech
print(brutus_speech)
#split text using space as a delimitter
words = brutus_speech.split(" ")
#clean up the words by removing punctuation
for word in words:
    word = word.strip(",.?!;:\n")
    print(word)