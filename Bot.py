
def check_message(message):
    print("WhatsApp Message Tester")
    print("-----------------------")
    print("Characters:", len(message))
    print("Unicode:", sum(ord(c) > 127 for c in message))
    print("Test completed successfully.")

message = input("Enter test message: ")
check_message(message)
