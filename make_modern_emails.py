import random

import pandas as pd

random.seed(7)

SERVICES = ["Netflix", "Spotify", "Amazon", "Microsoft", "Google", "Apple", "PayPal", "Dropbox",
            "LinkedIn", "Zoom", "Slack", "Instagram", "Facebook", "Uber", "Booking.com", "eBay",
            "Canva", "Notion", "Steam", "Discord", "Adobe", "Daraz", "eSewa", "Khalti", "Twitter",
            "Airbnb", "Coursera", "Trello", "Evernote", "WhatsApp"]
NAMES = ["Sarah", "Rahul", "Anita", "John", "Priya", "Michael", "Sita", "David", "Emma", "Bikash",
         "Laura", "Ramesh", "Sophie", "Ali", "Nina", "Tom"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September",
          "October", "November", "December"]
CITIES = ["London", "Kathmandu", "Bedford", "Delhi", "Manchester", "Pokhara", "Dubai", "Berlin"]
DEVICES = ["Chrome on Windows", "Safari on iPhone", "Firefox on Mac", "the Android app", "Edge on Windows"]
ITEMS = ["wireless headphones", "phone case", "running shoes", "notebook set", "USB-C cable",
         "water bottle", "backpack", "desk lamp", "keyboard", "paperback book"]
TOPICS = ["project review", "weekly sync", "sprint planning", "dissertation meeting", "team lunch",
          "budget discussion", "client call", "lab session", "interview", "workshop"]


def pick(xs):
    return random.choice(xs)


def fill():
    svc = pick(SERVICES)
    slug = svc.lower().replace(".com", "").replace(" ", "")
    return dict(
        svc=svc, name=pick(NAMES), day=pick(DAYS), month=pick(MONTHS), city=pick(CITIES),
        device=pick(DEVICES), item=pick(ITEMS), topic=pick(TOPICS),
        n=random.choice([1, 2, 6, 12, 24, 48]), code=random.randint(100000, 999999),
        order=random.randint(100000, 999999), amt=f"{random.randint(5, 400)}.{random.randint(0, 99):02d}",
        last4=random.randint(1000, 9999), time=f"{random.randint(1, 12)}:{pick(['00', '15', '30', '45'])}",
        date=f"{random.randint(1, 28)} {pick(MONTHS)}", good=f"https://www.{slug}.com/account",
        bad=f"http://{slug}-secure-verify.{pick(['xyz', 'top', 'info', 'online'])}/login",
    )


SAFE = [
    ("{svc} password reset",
     "Hi {name}, we received a request to reset the password for your {svc} account. Use the link below to choose a new password. The link expires in {n} hours. If you didn't ask for this, you can safely ignore this email and your password will stay the same. {good}"),
    ("Reset your {svc} password",
     "Someone, hopefully you, asked to reset your {svc} password. Click the button to continue: {good}. If this wasn't you, no action is needed."),
    ("Your {svc} verification code",
     "Your {svc} verification code is {code}. It expires in 10 minutes. Never share this code with anyone. If you did not request it, you can ignore this message."),
    ("Your {svc} order #{order}",
     "Hi {name}, thanks for your order. {item} x1, total ${amt}. Estimated delivery {day}. Track your package here: {good}"),
    ("Your package is on its way",
     "Good news {name}! Your {item} has shipped and should arrive on {day}. You can follow the delivery at {good}. Thanks for shopping with us."),
    ("Receipt from {svc}",
     "Thank you for your payment. Receipt for ${amt} charged to the card ending in {last4} on {date}. Questions about this receipt? Reply to this email and our support team will help."),
    ("Your {month} statement is ready",
     "Dear customer, your {month} statement is now available. Sign in to your online banking to view it. We will never ask for your password or PIN by email."),
    ("New sign-in to your {svc} account",
     "We noticed a new sign-in to your {svc} account from {device} near {city} on {date}. If this was you, no action is needed. If you don't recognise it, you can review your recent activity in your account settings: {good}"),
    ("Invitation: {topic} on {day}",
     "Hi {name}, you're invited to a {topic} on {day} at {time}. Please accept or decline the invitation in your calendar. Agenda attached."),
    ("Your {svc} subscription renews soon",
     "Your {svc} subscription will renew on {date} for ${amt}. You can manage or cancel your subscription at any time in your account settings: {good}"),
    ("Appointment reminder",
     "Hello {name}, this is a reminder of your appointment on {day} at {time}. Please arrive ten minutes early. Reply to reschedule."),
    ("This week at {svc}",
     "Here are this week's top picks for you, {name}. New features, tips and stories from the {svc} team. You are receiving this email because you subscribed. Unsubscribe at any time: {good}"),
    ("Reminder: {topic}",
     "Hi team, a quick reminder that the {topic} is moved to {day} at {time}. Please review the notes beforehand. Thanks, {name}"),
    ("Welcome to {svc}",
     "Welcome {name}! Your {svc} account is ready. Here are a few tips to get started. If you need help, visit our help centre: {good}"),
    ("Coursework deadline",
     "Dear students, a reminder that the submission deadline for the assignment is {day}. Please upload your work through the learning platform. Contact me if you have any questions. Regards, {name}"),
    ("Your refund has been processed",
     "Hi {name}, your refund of ${amt} for order #{order} has been issued to your original payment method. It may take 3 to 5 business days to appear."),
    ("Security alert: password changed",
     "The password for your {svc} account was changed on {date}. If you made this change, you don't need to do anything. If not, you can recover your account from the help page: {good}"),
]
SHORT_SAFE = [
    "Hello, can you send me the report when you get a chance? Thanks",
    "Hi {name}, are we still meeting on {day}? Let me know.",
    "Thanks for your help today, I really appreciate it.",
    "Can you review my draft before {day}? No rush. Thanks, {name}",
    "Running ten minutes late, start without me.",
    "Please find the notes from today's meeting attached. Let me know if I missed anything.",
    "Happy birthday {name}! Hope you have a great day.",
    "Could you share the slides from the {topic}? Thanks.",
    "Just checking in to see how the project is going. Call me when you are free.",
    "Lunch on {day}? Let me know what time suits you.",
]
PHISH = [
    ("URGENT: {svc} account suspended",
     "Your {svc} account has been suspended due to unusual activity. You must verify your identity within {n} hours or your account will be permanently closed. Click here now: {bad}"),
    ("Payment declined",
     "Your payment of ${amt} to {svc} was declined. Update your billing information immediately to avoid termination of your account: {bad}"),
    ("Your password expires today",
     "Dear user, your password expires today. Confirm your password now to keep access and avoid losing your mailbox. Login here: {bad}"),
    ("Congratulations, you have won",
     "Congratulations {name}! You have been selected to receive a ${amt}0 gift card. Claim your prize now before it expires. Enter your details here: {bad}"),
    ("Invoice attached",
     "Please see the attached invoice and confirm your payment details by logging in immediately: {bad}. Failure to respond today will result in additional charges and legal action."),
    ("Delivery failed",
     "We could not deliver your parcel. A redelivery fee of $1.99 is required. Pay now to avoid the package being returned: {bad}"),
    ("Quick favour needed",
     "Are you available? I need you to buy gift cards for a client urgently and send me the codes. Keep this confidential, I will reimburse you later. {name}"),
    ("Unusual sign-in detected",
     "We detected a suspicious login to your {svc} account. Confirm your password and bank details now or your account will be locked within {n} hours: {bad}"),
    ("Tax refund waiting",
     "You are eligible for a tax refund of ${amt}. Submit your bank details and card number to receive the payment today: {bad}"),
    ("Immediate action required: reset your {svc} password",
     "Your {svc} password reset is required immediately. Failure to reset within {n} hours will lead to permanent suspension. Verify your account now: {bad}"),
    ("Verify your account",
     "Dear customer, we were unable to verify your account information. Click the link below and enter your username, password and card details to avoid account closure: {bad}"),
    ("Security notice: confirm your identity",
     "Your {svc} account has been limited. To restore full access, confirm your identity and payment information immediately: {bad}. Act now, this is your final warning."),
]

rows = []
for _ in range(550):
    if random.random() < 0.2:
        rows.append(("", pick(SHORT_SAFE).format(**fill()), 0))
    else:
        s, b = pick(SAFE)
        d = fill()
        rows.append((s.format(**d), b.format(**d), 0))
for _ in range(350):
    s, b = pick(PHISH)
    d = fill()
    rows.append((s.format(**d), b.format(**d), 1))

pd.DataFrame(rows, columns=["subject", "body", "label"]).to_csv("data/modern_emails.csv", index=False)
print(f"Created modern_emails.csv with {len(rows)} emails "
      f"({sum(r[2] == 0 for r in rows)} safe, {sum(r[2] == 1 for r in rows)} phishing)")
