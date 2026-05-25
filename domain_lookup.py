import whois

def domain_lookup(domain):

    print("\n[+] WHOIS Lookup Started...\n")

    try:
        domain_info = whois.whois(domain)

        print("Domain Name:", domain_info.domain_name)
        print("Registrar:", domain_info.registrar)
        print("Creation Date:", domain_info.creation_date)
        print("Expiration Date:", domain_info.expiration_date)
        print("Name Servers:", domain_info.name_servers)

    except Exception as e:
        print("Error:", e)