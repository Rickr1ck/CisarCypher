def caesar_cipher(text, shift, mode="encrypt"):
    if mode not in ["encrypt", "decrypt"]:
        raise ValueError("Mode must be 'encrypt' or 'decrypt'.")
    
    if not isinstance(shift, int):
        raise ValueError("Shift must be an integer.")
    
    if mode == "decrypt":
        shift = -shift
    
    result = ""
    for char in text:
        if char.isalpha():  # Only process letters
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        elif char.isdigit():
            # Skip digits entirely (don’t include them in result)
            continue
        else:
            # Keep spaces and punctuation
            result += char
    return result


def main():
    print("=== Caesar Cipher Utility ===")
    text = input("Enter text: ")
    
    while True:
        # Check if text contains digits
        if any(char.isdigit() for char in text):
            print("Error: Numbers are not allowed in the text.")
            text = input("Enter new text (letters only): ")
            continue

        print("\nWhat would you like to do?")
        print("1. Encode")
        print("2. Decode")
        print("3. New text")
        print("4. Exit")
        
        choice = input("Choose an option (1-4): ").strip()
        
        if choice == "1":
            try:
                shift = int(input("Enter shift (integer): "))
                text = caesar_cipher(text, shift, "encrypt")
                print(f"Encoded result: {text}")
            except Exception as e:
                print(f"Error: {e}")
        
        elif choice == "2":
            try:
                shift = int(input("Enter shift (integer): "))
                text = caesar_cipher(text, shift, "decrypt")
                print(f"Decoded result: {text}")
            except Exception as e:
                print(f"Error: {e}")
        
        elif choice == "3":
            text = input("Enter new text: ")
        
        elif choice == "4":
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice. Please select 1–4.")


if __name__ == "__main__":
    main()