def get_letter_from_user():
    user_chice = input("Please choose one letter.") 
    return user_chice.lower

def valid_user_coice(user_chice,guessed_letters):
    return len(user_chice) == 1 and user_chice.isalpha() 

def is_chosen(user_chice,guessed_letters):
       return user_chice not in guessed_letters

def save_letter(user_chice,guessed_letters):
    guessed_letters.append(user_chice)
    return guessed_letters






