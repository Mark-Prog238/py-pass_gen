import customtkinter as ctk
import random
import string
import pyperclip

# Set appearance mode and color theme
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class PasswordGenerator:
    def __init__(self):
        self.app = ctk.CTk()
        self.app.title("Password Generator")
        self.app.geometry("500x770")
        self.app.resizable(False, False)
        
        # Variables
        self.password_var = ctk.StringVar()
        self.length_var = ctk.IntVar(value=12)
        self.uppercase_var = ctk.BooleanVar(value=True)
        self.lowercase_var = ctk.BooleanVar(value=True)
        self.numbers_var = ctk.BooleanVar(value=True)
        self.symbols_var = ctk.BooleanVar(value=True)
        
        self.create_widgets()
        
    def create_widgets(self):
        # Title
        title_label = ctk.CTkLabel(
            self.app, 
            text="�� Password Generator", 
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title_label.pack(pady=20)
        
        # Password display frame
        password_frame = ctk.CTkFrame(self.app)
        password_frame.pack(pady=20, padx=20, fill="x")
        
        # Password entry
        password_entry = ctk.CTkEntry(
            password_frame,
            textvariable=self.password_var,
            font=ctk.CTkFont(size=16),
            height=40,
            placeholder_text="Generated password will appear here..."
        )
        password_entry.pack(pady=10, padx=20, fill="x")
        
        # Copy button
        copy_button = ctk.CTkButton(
            password_frame,
            text="�� Copy",
            command=self.copy_password,
            height=35,
            fg_color="green"
        )
        copy_button.pack(pady=(0, 10), padx=20)
        
        # Length frame
        length_frame = ctk.CTkFrame(self.app)
        length_frame.pack(pady=20, padx=20, fill="x")
        
        length_label = ctk.CTkLabel(
            length_frame,
            text="Password Length:",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        length_label.pack(pady=(15, 5))
        
        # Length slider
        length_slider = ctk.CTkSlider(
            length_frame,
            from_=4,
            to=64,
            number_of_steps=60,
            variable=self.length_var,
            command=self.update_length_label
        )
        length_slider.pack(pady=10, padx=20, fill="x")
        
        # Length value label
        self.length_value_label = ctk.CTkLabel(
            length_frame,
            text=f"Length: {self.length_var.get()}",
            font=ctk.CTkFont(size=14)
        )
        self.length_value_label.pack(pady=(0, 15))
        
        # Character options frame
        options_frame = ctk.CTkFrame(self.app)
        options_frame.pack(pady=20, padx=20, fill="x")
        
        options_label = ctk.CTkLabel(
            options_frame,
            text="Character Options:",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        options_label.pack(pady=(15, 10))
        
        # Checkboxes
        uppercase_check = ctk.CTkCheckBox(
            options_frame,
            text="Uppercase Letters (A-Z)",
            variable=self.uppercase_var,
            font=ctk.CTkFont(size=14)
        )
        uppercase_check.pack(pady=5, padx=20, anchor="w")
        
        lowercase_check = ctk.CTkCheckBox(
            options_frame,
            text="Lowercase Letters (a-z)",
            variable=self.lowercase_var,
            font=ctk.CTkFont(size=14)
        )
        lowercase_check.pack(pady=5, padx=20, anchor="w")
        
        numbers_check = ctk.CTkCheckBox(
            options_frame,
            text="Numbers (0-9)",
            variable=self.numbers_var,
            font=ctk.CTkFont(size=14)
        )
        numbers_check.pack(pady=5, padx=20, anchor="w")
        
        symbols_check = ctk.CTkCheckBox(
            options_frame,
            text="Special Symbols (!@#$%^&*)",
            variable=self.symbols_var,
            font=ctk.CTkFont(size=14)
        )
        symbols_check.pack(pady=5, padx=20, anchor="w")
        
        # Buttons frame
        buttons_frame = ctk.CTkFrame(self.app)
        buttons_frame.pack(pady=20, padx=20, fill="x")
        
        # Generate button
        generate_button = ctk.CTkButton(
            buttons_frame,
            text="🚀 Generate Password",
            command=self.generate_password,
            height=45,
            font=ctk.CTkFont(size=16, weight="bold"),
            fg_color="blue"
        )
        generate_button.pack(pady=10, padx=20, fill="x")
        
        # Clear button
        clear_button = ctk.CTkButton(
            buttons_frame,
            text="🗑️ Clear",
            command=self.clear_password,
            height=35,
            fg_color="red"
        )
        clear_button.pack(pady=(0, 10), padx=20, fill="x")
        
        # Bind Enter key to generate password
        self.app.bind("<Return>", lambda event: self.generate_password())
        
    def update_length_label(self, value):
        self.length_value_label.configure(text=f"Length: {int(value)}")
        
    def generate_password(self):
        # Check if at least one character type is selected
        if not any([self.uppercase_var.get(), self.lowercase_var.get(), 
                    self.numbers_var.get(), self.symbols_var.get()]):
            self.password_var.set("Please select at least one character type!")
            return
        
        # Build character pool
        chars = ""
        if self.uppercase_var.get():
            chars += string.ascii_uppercase
        if self.lowercase_var.get():
            chars += string.ascii_lowercase
        if self.numbers_var.get():
            chars += string.digits
        if self.symbols_var.get():
            chars += "!@#$%^&*()_+-=[]{}|;:,.<>?"
        
        # Generate password
        length = self.length_var.get()
        password = ''.join(random.choice(chars) for _ in range(length))
        self.password_var.set(password)
        
    def copy_password(self):
        password = self.password_var.get()
        if password and password != "Generated password will appear here..." and "Please select" not in password:
            try:
                pyperclip.copy(password)
            except ImportError:
                self.password_var.set("Install pyperclip: pip install pyperclip")
        else:
            self.password_var.set("No password to copy!")
            
    def clear_password(self):
        self.password_var.set("")
        
    def run(self):
        self.app.mainloop()

if __name__ == "__main__":
    app = PasswordGenerator()
    app.run()