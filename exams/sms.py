import africastalking

username = "sandbox"
api_key = "YOUR_API_KEY"

africastalking.initialize(username, api_key)

sms = africastalking.SMS

def send_result_sms(phone, message):

    sms.send(message, [phone])
    # your SMS sending logic here
    print(f"Sending SMS to {phone_number}: {message}")