import requests
def trivia():
    url="https://opentdb.com/api.php?amount=1&type=multiple"
    response=requests.get(url)
    if response.status_code==200:
        print("Your trivia has been served!", response.json())
        ivia_data=response.json()
        trivia_data= ivia_data["results"][0]
        return f"{trivia_data['type']} \n {trivia_data['difficulty']} \n {trivia_data['category']} \n {trivia_data['question']} \n Correct answer:{trivia_data['correct_answer']} \n Here are some incorrect responses: {trivia_data['incorrect_answers']}"
    else:
        print("Sorry, could not fetch data :(")
def main():
    while True:
        print(f"Time for a quiz! Let us give you some questions.")
        inoy=input("If you're a scaredy cat or forgot to study, you can press 'q' to exit. \n But, press 'g' to continue.")
        if inoy== "q":
            print("Try again next time!")
            break
        elif inoy =="g":
            inoy2=trivia()
            print(inoy2)
        else:
            print("You left me no choice, you didnt follow the instructions.")
            break
if __name__ == "__main__":
    main()