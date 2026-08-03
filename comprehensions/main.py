
# Julius Caesar Act 4, Scene 3, 218–224
brutus_speech = "There is a tide in the affairs of men \nWhich, taken at the flood, leads on to fortune; \nOmitted, all the voyage of their life \nIs bound in shallows and in miseries. \nOn such a full sea are we now afloat, \nAnd we must take the current when it serves, \nOr lose our ventures."

# print out the text of this speech
print(brutus_speech)
#split text using space as a delimitter
words = brutus_speech.split(" ")
#clean up the words by removing punctuation
for word in words:
    word = word.strip(",.?!;:\n")
    # print(len(word))

checksum = 0
for num in range(0, 20):
    number_words = len([x for x in words if len(x) == num])
    if number_words > 0:
        checksum += number_words
        print(f"{num} - letter words: {number_words}")
print(f"\nChecksum total: {checksum}")        