import requests

social_sites = {
    "GitHub": "https://github.com/{}",
    "Instagram": "https://www.instagram.com/{}",
    "Twitter": "https://twitter.com/{}",
    "Reddit": "https://www.reddit.com/user/{}",
    "Pinterest": "https://www.pinterest.com/{}"
}

def check_username(username):

    print("\n[+] Searching Username...\n")

    for site, url in social_sites.items():

        profile_url = url.format(username)

        try:
            response = requests.get(profile_url)

            if response.status_code == 200:
                print(f"[FOUND] {site}: {profile_url}")
            else:
                print(f"[NOT FOUND] {site}")

        except:
            print(f"[ERROR] Unable to connect to {site}")