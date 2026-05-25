from urllib.parse import urlparse

def email_lookup(email):

    print("\n[+] Email Analysis...\n")

    try:
        domain = email.split("@")[1]

        print("Email Domain:", domain)

        parsed = urlparse("https://" + domain)

        print("Website:", parsed.netloc)

    except:
        print("Invalid Email Address")