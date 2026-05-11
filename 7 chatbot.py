print("----- Customer Support Chatbot -----")

while True:

    user = input("You: ").lower()

    if user == "hello" or user == "hi":

        print("Bot: Hello! Welcome to Customer Support.")

    elif "product" in user:

        print("Bot: We provide laptops, mobiles and accessories.")

    elif "price" in user:

        print("Bot: Prices depend on the product model.")

    elif "delivery" in user:

        print("Bot: Delivery takes 3 to 5 working days.")

    elif "payment" in user:

        print("Bot: We accept UPI, Debit Card and Credit Card.")

    elif "return" in user:

        print("Bot: Return is available within 7 days.")

    elif user == "bye":

        print("Bot: Thank you for visiting.")

        break

    else:

        print("Bot: Sorry, I did not understand.")