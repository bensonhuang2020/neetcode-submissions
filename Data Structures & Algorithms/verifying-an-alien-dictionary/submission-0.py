class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        # create an order index based on the index of the characters appearing in the order string. then, create a comparator function that creates an index for each letter appearing. use this to sort the words and compare with the input to see if they match.
        order_index = {char: i for i, char in enumerate(order)}
        
        def compare(word):
            return [order_index[c] for c in word]

        sorted_words = sorted(words, key=compare)
        return sorted_words == words