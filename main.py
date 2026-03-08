from kivymd.app import MDApp
from kivy.lang import Builder
import random
import string
from kivy.core.clipboard import Clipboard



class SecurePassApp(MDApp):

    def build(self):
        self.theme_cls.primary_palette = "Blue"
        return Builder.load_file("securepass.kv")   # IMPORTANT FIX

    def generate_password(self):
        length = int(self.root.ids.length_slider.value)
        chars = ""

        if self.root.ids.upper.active:
            chars += string.ascii_uppercase
        if self.root.ids.lower.active:
            chars += string.ascii_lowercase
        if self.root.ids.digits.active:
            chars += string.digits
        if self.root.ids.symbols.active:
            chars += string.punctuation

        if not chars:
            return "Select at least one option"

        password = "".join(random.choice(chars) for _ in range(length))
        return password

    def check_strength(self, password):
        if password.startswith("Select"):
            return ""

        score = 0

        if len(password) >= 8:
            score += 1
        if len(password) >= 12:
            score += 1
        if any(c.isdigit() for c in password):
            score += 1
        if any(c in string.punctuation for c in password):
            score += 1

        if score <= 1:
            return "Strength: Weak"
        elif score <= 3:
            return "Strength: Medium"
        else:
            return "Strength: Strong"

    def copy_password(self):
        try:
            password = self.root.ids.password_text.text

            if password.startswith("Select") or password == "":
                print("No password to copy")
                return

            Clipboard.copy(password)
            print("Password copied to clipboard")

        except Exception as e:
            print("Error while copying:", e)


SecurePassApp().run()
