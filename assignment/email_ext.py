import re,string


def extract_email(text):
    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9._-]+\.[a-zA-Z]{2,}"
    emails = re.findall(email_pattern, text)
    return emails

text = "Your email is 123reer@gmail.com from there forwrd this message to vydwvye11@gail.com"
emails = extract_email(text)
print(emails)



