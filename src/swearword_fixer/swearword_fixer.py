"""
Fix Four Letter Word
by Yellowpandasomething (Cesar Welsh)
TODO: READ the README for more specific details
    * Define the following function:
        + swearword_fixer: replace all vowels in a four-letter word with corresponding symbols
        + see the readme for more details
    * Run pytest `pytest`
"""


# Define function
def swearword_fixer(phrase):
    """
    DECLARE STRING censored as ""
    FUNCTION swearword_fixer(STRING phrase)
    DECLARE INTEGER space_count as 0
    SET phrase = phrase without spaces in the front or back
    FOR i = 0 TO length of phrase - 1
        IF current letter of phrase is equal to a space THEN
            ADD 1 to space_count
        END IF
    END FOR
    IF length of phrase - space_count == 4
        FOR i = 0 TO length of phrase - 1
            IF current letter of phrase is equal to "a" or "A"
                SET censored = what it has and "@"
            ELSE IF current letter of phrase is equal to "e" or "E"
                SET censored = what it has and "#"
            ELSE IF current letter of phrase is equal to "i" or "I"
                SET censored = what it has and "!"
            ELSE IF current letter of phrase is equal to "o" or "O"
                SET censored = what it has and "*"
            ELSE IF current letter of phrase is equal to "u" or "U"
                SET censored = what it has and "^"
            ELSE
                SET censored=what censored has and the current letter of phrase
            END IF
        END FOR
    ELSE
        SET censored = phrase
    END IF
    RETURN censored
    END FUNCTION
    """
    censored = ""
    space_count = 0
    phrase = phrase.strip()
    for i in range(len(phrase)):
        if phrase[i] == " ":
            space_count += 1
    if len(phrase) - space_count == 4:
        for i in range(len(phrase)):
            if phrase[i] == "a" or phrase[i] == "A":
                censored += "@"
            elif phrase[i] == "e" or phrase[i] == "E":
                censored += "#"
            elif phrase[i] == "i" or phrase[i] == "I":
                censored += "!"
            elif phrase[i] == "o" or phrase[i] == "O":
                censored += "*"
            elif phrase[i] == "u" or phrase[i] == "U":
                censored += "^"
            else:
                censored += phrase[i]
    else:
        censored = phrase
    return censored



if __name__ == "__main__":
    print("Feel free to call and test your function here.")
    print(swearword_fixer(input("Word to filter: ")))
    """
    Sample tests:
    fixed = swearword_fixer("idea")
    print(fixed)
    """