import datetime as dt
import random
import smtplib
now = dt.datetime.now()
month = now.month
day = now.day
randomizer = random.randint(1, 3)
my_email = "samuelg4317@gmail.com"
password = "qbov aewu qzwk aqkb"

if month == 9 and day == 25:
    with open(f"letters_folder/letter_{randomizer}.txt", "r") as letter:
        content = letter.read()

# First - specify the location of the email provider
    with smtplib.SMTP("smtp.gmail.com") as connection:
        # Second - Secure the connection by accessing the starttls class
        connection.starttls()
        # Third - Login
        connection.login(user=my_email, password=password)
        # Fourth - send message
        connection.sendmail(from_addr=my_email,
                            to_addrs=my_email,
                            msg=f"Subject: Happy birthday\n\n {content}")
