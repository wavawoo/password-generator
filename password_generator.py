import random
import string

class PasswordGenerator:
    def __init__(self):
        self.digits = '0123456789'
        self.lowercase_letters = 'abcdefghijklmnopqrstuvwxyz'
        self.uppercase_letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        self.punctuation = '!#$%&*+-=?@^_'
        self.ambiguous_chars = 'il1Lo0O'
    
    def validate_number(self, num_str):
        if num_str.isdigit() and int(num_str) > 0:
            return True
        else:
            print('Ошибка: введите положительное число.')
            return False
    
    def validate_yes_no(self, answer):
        if answer.lower() in ['да', 'нет']:
            return True
        else:
            print('Ошибка: введите "да" или "нет".')
            return False
    
    def generate_password(self, length, chars):
        return ''.join(random.choice(chars) for _ in range(length))
    
    def interactive_mode(self):
        print("\n" + "-" * 40)
        
        while True:
            num_passwords = input('Сколько паролей сгенерировать? ')
            if self.validate_number(num_passwords):
                num_passwords = int(num_passwords)
                break
        
        while True:
            password_length = input('Длина пароля? ')
            if self.validate_number(password_length):
                password_length = int(password_length)
                break
        
        chars = ''
        
        print("\nНастройки символов:")
        
        while True:
            include_digits = input('Включать цифры 0-9? (да/нет) ').lower()
            if self.validate_yes_no(include_digits):
                if include_digits == 'да':
                    chars += self.digits
                break
        
        while True:
            include_upper = input('Включать прописные буквы? (да/нет) ').lower()
            if self.validate_yes_no(include_upper):
                if include_upper == 'да':
                    chars += self.uppercase_letters
                break
        
        while True:
            include_lower = input('Включать строчные буквы? (да/нет) ').lower()
            if self.validate_yes_no(include_lower):
                if include_lower == 'да':
                    chars += self.lowercase_letters
                break
        
        while True:
            include_symbols = input('Включать символы !#$%&*+-=?@^_? (да/нет) ').lower()
            if self.validate_yes_no(include_symbols):
                if include_symbols == 'да':
                    chars += self.punctuation
                break
        
        if not chars:
            print("Ошибка: нужно выбрать хотя бы один тип символов.")
            return
        
        while True:
            exclude_ambiguous = input('Исключить неоднозначные символы (il1Lo0O)? (да/нет) ').lower()
            if self.validate_yes_no(exclude_ambiguous):
                if exclude_ambiguous == 'да':
                    for char in self.ambiguous_chars:
                        chars = chars.replace(char, '')
                break
        
        print(f"\nСГЕНЕРИРОВАННЫЕ ПАРОЛИ ({num_passwords} шт.):")
        print("-" * 50)
        
        for i in range(num_passwords):
            password = self.generate_password(password_length, chars)
            print(f"{i+1}. {password}")
    
    def quick_generate(self, length=12, include_digits=True, include_upper=True, 
                      include_lower=True, include_symbols=True, exclude_ambiguous=True):
        chars = ''
        
        if include_digits:
            chars += self.digits
        if include_upper:
            chars += self.uppercase_letters
        if include_lower:
            chars += self.lowercase_letters
        if include_symbols:
            chars += self.punctuation
        
        if exclude_ambiguous:
            for char in self.ambiguous_chars:
                chars = chars.replace(char, '')
        
        if not chars:
            chars = self.lowercase_letters + self.uppercase_letters + self.digits
        
        return self.generate_password(length, chars)


def main():
    generator = PasswordGenerator()
    
    while True:
        print("\n" + "-"*40)
        print("ГЕНЕРАТОР ПАРОЛЕЙ")
        print("-"*40)
        print("1. Интерактивная генерация")
        print("2. Быстрый пароль (12 символов)")
        print("3. Выход")
        
        choice = input("\nВыберите действие (1-3): ")
        
        if choice == '1':
            generator.interactive_mode()
        elif choice == '2':
            password = generator.quick_generate()
            print(f"\nВаш пароль: {password}")
        elif choice == '3':
            print("Конец!")
            break
        else:
            print("Неверный выбор. Попробуйте снова.")


if __name__ == "__main__":
    main()
