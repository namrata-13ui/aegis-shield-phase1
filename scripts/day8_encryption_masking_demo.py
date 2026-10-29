
from cryptography.fernet import Fernet, InvalidToken


def mask_bank(number):
    return "xxxx" + number[-4:]


def salary_band(salary):
    if salary < 30000:
        return "Entry band"
    elif salary < 60000:
        return "Mid band"
    return "Senior band"


def main():
    key = Fernet.generate_key()
    cipher = Fernet(key)

    employees = [
        {
            "name": f"Employee_{i:02d}",
            "salary": 25000 + i * 2500,
            "bank": f"9876543200{i:02d}"
        }
        for i in range(1, 21)
    ]

    print("DAY 8: ENCRYPTION AND MASKING DEMO")
    print("Fake employee records:", len(employees))

    encrypted = []
    for employee in employees:
        encrypted.append({
            "name": employee["name"],
            "salary_encrypted": cipher.encrypt(
                str(employee["salary"]).encode()
            ).decode(),
            "bank_encrypted": cipher.encrypt(
                employee["bank"].encode()
            ).decode()
        })

    print("\nEncrypted data (first employee):")
    print(encrypted[0])

    print("\nMasked display:")
    for employee in employees:
        print(
            f'{employee["name"]}: '
            f'Salary={salary_band(employee["salary"])}, '
            f'Bank={mask_bank(employee["bank"])}'
        )

    print("\nCorrect key test:")
    first = encrypted[0]
    print(
        "Decrypted salary:",
        cipher.decrypt(first["salary_encrypted"].encode()).decode()
    )
    print(
        "Decrypted bank:",
        cipher.decrypt(first["bank_encrypted"].encode()).decode()
    )
    print("Correct key: SUCCESS")

    print("\nWrong key test:")
    wrong_cipher = Fernet(Fernet.generate_key())
    try:
        wrong_cipher.decrypt(first["salary_encrypted"].encode())
        print("ERROR: Wrong key unexpectedly worked.")
    except InvalidToken:
        print("Wrong key: FAILED as expected.")

    print("\nNo-key test:")
    try:
        Fernet(None)
    except (TypeError, ValueError):
        print("A valid key is required for decryption.")

    print("\nDEMO COMPLETE")
    print("Demo key is temporary and is not saved to disk.")


if __name__ == "__main__":
    main()
