"""
Multi-Language Translator Tool - GUI Application
Uses deep_translator library for stable translation

Installation commands:
    pip install deep-translator
    pip install customtkinter
"""

import customtkinter as ctk
from tkinter import messagebox
from deep_translator import GoogleTranslator


# Language options with display names
LANGUAGES = {
    'English': 'en',
    'Turkish': 'tr',
    'German': 'de',
    'French': 'fr',
    'Spanish': 'es',
    'Italian': 'it',
    'Japanese': 'ja'
}


def detect_language(text):
    """
    Detect the source language of the input text.
    
    Args:
        text (str): The text to detect language for
        
    Returns:
        str: Language code (e.g., 'en', 'tr', 'de')
    """
    try:
        detected = GoogleTranslator().detect(text)
        return detected
    except Exception as e:
        return None


def translate_text(text, target_lang, source_lang=None):
    """
    Translate text from source language to target language.
    
    Args:
        text (str): The text to translate
        target_lang (str): Target language code (e.g., 'en', 'de', 'tr')
        source_lang (str, optional): Source language code. If None, auto-detects.
        
    Returns:
        str: Translated text
    """
    try:
        if source_lang:
            translator = GoogleTranslator(source=source_lang, target=target_lang)
        else:
            translator = GoogleTranslator(target=target_lang)
        
        translated = translator.translate(text)
        return translated
    except Exception as e:
        raise Exception(f"Translation failed: {e}")


def on_translate():
    """Handle the translate button click event."""
    # Get input text
    source_text = source_textbox.get("1.0", "end").strip()
    
    # Validate input
    if not source_text:
        messagebox.showerror("Error", "Please enter some text to translate.")
        return
    
    # Get selected target language
    selected_lang = target_lang_combo.get()
    if not selected_lang:
        messagebox.showerror("Error", "Please select a target language.")
        return
    
    # Get language code
    target_lang_code = LANGUAGES.get(selected_lang)
    if not target_lang_code:
        messagebox.showerror("Error", "Invalid language selection.")
        return
    
    # Clear output box
    output_textbox.configure(state="normal")
    output_textbox.delete("1.0", "end")
    output_textbox.configure(state="disabled")
    
    # Update button state
    translate_button.configure(state="disabled", text="Translating...")
    root.update()
    
    try:
        # Detect source language
        detected_lang = detect_language(source_text)
        
        # Translate text
        translated_text = translate_text(source_text, target_lang_code, detected_lang)
        
        # Display result (enable textbox, insert text, then disable)
        output_textbox.configure(state="normal")
        output_textbox.delete("1.0", "end")
        output_textbox.insert("1.0", translated_text)
        output_textbox.configure(state="disabled")
        
    except Exception as e:
        error_msg = f"Translation failed!\n\nError: {str(e)}\n\nPossible reasons:\n"
        error_msg += "- Internet connection is required\n"
        error_msg += "- Translation service is temporarily unavailable\n"
        error_msg += "- Invalid text or language code"
        messagebox.showerror("Translation Error", error_msg)
        output_textbox.configure(state="normal")
        output_textbox.delete("1.0", "end")
        output_textbox.configure(state="disabled")
    
    finally:
        # Restore button state
        translate_button.configure(state="normal", text="Translate")


def main():
    """Main function to create and run the GUI application."""
    global root, source_textbox, target_lang_combo, output_textbox, translate_button
    
    # Configure customtkinter appearance
    ctk.set_appearance_mode("Dark")  # Options: "Light", "Dark", "System"
    ctk.set_default_color_theme("blue")  # Options: "blue", "green", "dark-blue"
    
    # Create main window
    root = ctk.CTk()
    root.title("Language Translator")
    root.geometry("600x500")
    root.resizable(False, False)
    
    # Configure padding
    padding = 20
    
    # Top section: Source Text
    source_frame = ctk.CTkFrame(root, corner_radius=10)
    source_frame.pack(fill="both", expand=True, padx=padding, pady=(padding, padding//2))
    
    source_label = ctk.CTkLabel(
        source_frame,
        text="Source Text",
        font=ctk.CTkFont(size=14, weight="bold")
    )
    source_label.pack(anchor="w", pady=(15, 10), padx=15)
    
    source_textbox = ctk.CTkTextbox(
        source_frame,
        height=120,
        font=ctk.CTkFont(size=12),
        corner_radius=8,
        wrap="word"
    )
    source_textbox.pack(fill="both", expand=True, padx=15, pady=(0, 15))
    
    # Middle section: Target Language and Translate Button
    control_frame = ctk.CTkFrame(root, fg_color="transparent")
    control_frame.pack(fill="x", padx=padding, pady=padding//2)
    
    # Target Language Selection
    lang_label = ctk.CTkLabel(
        control_frame,
        text="Target Language:",
        font=ctk.CTkFont(size=12)
    )
    lang_label.pack(side="left", padx=(0, 10))
    
    target_lang_combo = ctk.CTkComboBox(
        control_frame,
        values=list(LANGUAGES.keys()),
        width=180,
        font=ctk.CTkFont(size=12),
        corner_radius=8,
        dropdown_font=ctk.CTkFont(size=12),
        state="readonly"
    )
    target_lang_combo.set("English")  # Default selection
    target_lang_combo.pack(side="left", padx=(0, 15))
    
    # Translate Button
    translate_button = ctk.CTkButton(
        control_frame,
        text="Translate",
        command=on_translate,
        font=ctk.CTkFont(size=14, weight="bold"),
        width=150,
        height=40,
        corner_radius=10,
        fg_color="#1f538d",
        hover_color="#14375e"
    )
    translate_button.pack(side="left")
    
    # Bottom section: Translated Text
    output_frame = ctk.CTkFrame(root, corner_radius=10)
    output_frame.pack(fill="both", expand=True, padx=padding, pady=(padding//2, padding))
    
    output_label = ctk.CTkLabel(
        output_frame,
        text="Translated Text",
        font=ctk.CTkFont(size=14, weight="bold")
    )
    output_label.pack(anchor="w", pady=(15, 10), padx=15)
    
    output_textbox = ctk.CTkTextbox(
        output_frame,
        height=120,
        font=ctk.CTkFont(size=12),
        corner_radius=8,
        wrap="word",
        state="disabled"
    )
    output_textbox.pack(fill="both", expand=True, padx=15, pady=(0, 15))
    
    # Center window on screen
    root.update_idletasks()
    x = (root.winfo_screenwidth() // 2) - (600 // 2)
    y = (root.winfo_screenheight() // 2) - (500 // 2)
    root.geometry(f"600x500+{x}+{y}")
    
    # Run the application
    root.mainloop()


if __name__ == "__main__":
    main()

