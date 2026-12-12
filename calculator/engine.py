def main():
    print(tokenize("20%-5"))

def tokenize(text):
    tokens = []
    current_token = ""
    for char in text:
        if char.isspace():
            continue
        if char.isdigit() or char == ".":
            current_token += char
        elif char == "-" and current_token == "" and (not tokens or tokens[-1] in "+-*/"):
            current_token += char
        elif char in "+-*/%":
            if current_token:
                tokens.append(current_token)
                current_token = ""
            tokens.append(char)
        else:
            raise ValueError(f"Invalid expression '{char}'")
    if current_token:
        tokens.append(current_token)
    return tokens

if __name__ == "__main__":
    main()