"""- w: write (overwrites existing content)
- a: append
- r: read
- r+: read and write"""

FILE = 'file_handling_demo.txt'

def main():
    with open(FILE, 'w', encoding = 'utf-8') as file:
        file.write('python file handling\n')
        file.write('this line was written using write mode. \n')
    print('file written successfully.')
    
    with open(FILE, 'a', encoding = 'utf-8') as file:
        file.write('this line was added using append mode. \n')
    print('new line appended successfully.')
    
    print('\nreading this file:')
    try:
        with open(FILE, 'r', encoding = 'utf-8') as file:
            print(file.read())
    except FileNotFoundError:
        print(f"Error : {FILE} was not found.")
    except OSError as error:
        print("File error:", error)
        
        
    try:
        with open(FILE, "r+", encoding='utf-8') as file:
            existing_content = file.read()
            print('number of characters in the file: ', len(existing_content))
            file.seek(0,2)
            file.write('this line was added using r+ mode. \n')
    except FileNotFoundError:
        print(f"Error: {FILE} was not found.")
    except OSError as error:
        print("File error:", error)
        
if __name__ == '__main__':
    main()