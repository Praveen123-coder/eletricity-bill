from twilio.rest import Client

# Twilio account details
account_sid = "AC3059e8ac2c146f2bee4206653fe4676f"
auth_token = "15bbf3772de11108660c193c1bd8bb8d"

client = Client(account_sid, auth_token)

# Call with voice reminder
call = client.calls.create(
    twiml='''
    <Response>
        <Say voice="alice">
        Reminder. Please pay your electricity bill today.
        </Say>
    </Response>
    ''',
    to="+918978446538",
    from_="+13505005895"
)

print("Call initiated successfully:", call.sid)
