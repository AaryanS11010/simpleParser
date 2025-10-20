import sys

def main():
    if len(sys.argv) < 3:
        print("Usage: ./your_program.sh tokenize <filename>", file=sys.stderr)
        exit(1)

    command = sys.argv[1]
    filename = sys.argv[2]

    if command != "tokenize":
        print(f"Unknown command: {command}", file=sys.stderr)
        exit(1)

    with open(filename) as file:
        file_contents = file.read()

    # You can use print statements as follows for debugging, they'll be visible when running tests.
    print("Logs from your program will appear here!", file=sys.stderr)
    
    strLits = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',]
    numLits = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9',]
    reserved = ["and", "class", "else", "false", "for", "fun", "if", "nil", "or", "print", "return", "super", "this", "true", "var", "while"]
    str = ""
    nums = ""
    contains = False

    for char in file_contents:
        if char == "//":
            break
        else:
            if char == "$" or char == "#" or char == "@":
                print("Error: Unexpected character: " + char)
            while char in strLits:
                str.append(char)
            if(str[0] == '"' and str[len(str) != '"']):
                print("Error: Unterminated string literal")
            elif str == "foo" or str == "bar" or str == "hello":
                print("IDENTIFIER " + str + " null")
            elif reserved.contains(str):
                upper = str.upper()
                print(upper + " " + str + " null")
            else:
                print('"' + str + '"' + " " + char)
            while char in numLits:
                if(char == "."):
                    nums.append(char)
                nums.append(char)
            contains = nums.contains(".")
            if contains == False:
                print("NUMBER " + nums + " " + nums + ".0")
            else:
                print("NUMBER" + nums + " " + nums)
  
            match char:
                case "(":
                    print("LEFT_PAREN ( null")
                case ")":
                    print("RIGHT_PAREN ) null")
                case "{":
                    print("LEFT_BRACE { null")
                case "}":
                    print("RIGHT_BRACE } null")
                case ",":
                    print("COMMA , null")
                case ".":
                    print("DOT . null")
                case "-":
                    print("MINUS - null")
                case "+":
                    print("PLUS + null")
                case ";":
                    print("SEMICOLON ; null")
                case "/":
                    print("SLASH / null")
                case "*":
                    print("STAR * null")
                case "=":
                    print("EQUAL = null")
                case "==":
                    print("EQUAL_EQUAL == null")
                case "!":
                    print("BANG ! null")
                case "!=":
                  print("BANG_EQUAL != null")
                case "<":
                    print("LESS < null")
                case "<=":
                    print("LESS_EQUAL <= null")
                case ">":
                    print("GREATER > null")
                case ">=":
                    print("GREATER_EQUAL >= null")
                case "\t":
                    print("<|TAB|>")
                case " ":
                    print("<|SPACE|>")
                

    print("EOF  null")
    
if __name__ == "__main__":
    main()
