# Exercise 1: Call History


# Step 1: Create the Phone class
class Phone:
    def __init__(self, phone_number):
        self.phone_number = phone_number
        self.call_history = []
        self.messages = []

    # Step 2: Create the call method
    def call(self, other_phone):
        call_details = f"{self.phone_number} called {other_phone.phone_number}"
        print(call_details)
        self.call_history.append(call_details)

    # Step 3: Show call history
    def show_call_history(self):
        print(f"Call history for {self.phone_number}:")
        for call in self.call_history:
            print(call)

    # Step 4: Send a message
    def send_message(self, other_phone, content):
        message = {
            "to": other_phone,
            "from": self,
            "content": content
        }

        self.messages.append(message)
        other_phone.messages.append(message)

    # Step 5: Show outgoing messages
    def show_outgoing_messages(self):
        print(f"Outgoing messages from {self.phone_number}:")
        for message in self.messages:
            if message["from"] == self:
                print(f"To: {message['to'].phone_number}")
                print(f"Message: {message['content']}")

    # Step 6: Show incoming messages
    def show_incoming_messages(self):
        print(f"Incoming messages for {self.phone_number}:")
        for message in self.messages:
            if message["to"] == self:
                print(f"From: {message['from'].phone_number}")
                print(f"Message: {message['content']}")

    # Step 7: Show messages from a specific phone
    def show_messages_from(self, other_phone):
        print(f"Messages from {other_phone.phone_number}:")
        for message in self.messages:
            if message["from"] == other_phone and message["to"] == self:
                print(message["content"])


# Step 8: Create Phone objects
phone1 = Phone("050-1234567")
phone2 = Phone("050-9876543")
phone3 = Phone("050-5555555")


# Step 9: Test phone calls
phone1.call(phone2)
phone2.call(phone1)
phone1.call(phone3)

print()

# Step 10: Test sending messages
phone1.send_message(phone2, "Hello! How are you?")
phone2.send_message(phone1, "I am fine, thank you!")
phone3.send_message(phone1, "Hi! Nice to meet you.")

print()

# Step 11: Display call history
phone1.show_call_history()

print()

# Step 12: Display outgoing messages
phone1.show_outgoing_messages()

print()

# Step 13: Display incoming messages
phone1.show_incoming_messages()

print()

# Step 14: Display messages from phone2
phone1.show_messages_from(phone2)
