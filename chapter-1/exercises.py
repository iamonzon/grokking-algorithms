from binary_search import binary_search


def main():
    print(binary_search([1,2,3], 3))
    """
    Q: Suppose you have a sorted list of 128 names, 
    and you’re searching through it using 
    binary search. What’s the maximum number of steps 
    it would take?

    A: O(log 128) -> 2^8 = 256 -> 2^7 = 128
    7 steps.
    """

    """
    Q: Suppose you double the size of the list. 
    What’s the maximum number of steps now?

    A: It's just 1 step more since the search cuts by halves
    """

    """
    Give the run time for each of these scenarios in terms of big O. 
    Q: You have a name, and you want to find the person’s phone number in the phone book. 
    A: O(log n) -> sorted, binary_search

    Q: 1.4 You have a phone number, and you want to find the person’s name in the phone book. 
    (Hint: You’ll have to search through the whole book!) 
    A: O(n) -> non-sorted, linear search

    Q: 1.5 You want to read the numbers of every person in the phone book. 
    A: uh, would guess O(n) but might be asking for another operation of reading

    Q: 1.6 You want to read the numbers of just the As. 
    (This is a tricky one! It involves concepts that are covered more in chapter 4. 
    Read the answer—you may be surprised!)

    """

if __name__ == "__main__":
    main()
