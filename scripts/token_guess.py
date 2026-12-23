"""token_guess.py - rough token count from text length."""
def guess(text, chars_per_token=4):
    return max(1, round(len(text) / chars_per_token))

if __name__ == "__main__":
    print(guess("Please summarise the attached site meeting notes in five bullets."))
