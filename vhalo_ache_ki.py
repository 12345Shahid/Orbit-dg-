import requests
import json

# test script - shob thik ache ki? 🤔
BASE_URL = "http://localhost:8000/api/"
AUTH_URL = "http://localhost:8000/auth/jwt/create/"

def check_it():
    # 1. login test
    try:
        res = requests.post(AUTH_URL, data={"username": "vhalo_admin", "password": "pass"})
        if res.status_code != 200:
            print("❌ Login fail hoise!")
            return
        token = res.json().get("access")
        print("✅ Login thik ache!")
        
        headers = {"Authorization": f"Bearer {token}"}
        
        # 2. check jaggas
        res = requests.get(BASE_URL + "jaggas/", headers=headers)
        if res.status_code == 200:
            print(f"✅ Jaggas dekhchi: {len(res.json())}")
        else:
            print("❌ Jagga pachi na!")

        # 3. create a jagga
        res = requests.post(BASE_URL + "jaggas/", headers=headers, data={"naam": "Test Jagga", "malik": 1})
        if res.status_code == 201:
            print("✅ Notun jagga banano hoise!")
        else:
            print(f"❌ Jagga banano gelo na! {res.status_code} {res.text}")

    except Exception as e:
        print(f"❌ Error: {str(e)}")

# todo: run this when server is up 😂
if __name__ == "__main__":
    check_it()
