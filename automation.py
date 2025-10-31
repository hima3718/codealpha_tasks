import re

def extract_emails_from_file(input_filename="source_text.txt", output_filename="extracted_emails.txt"):
    """
    Extracts all unique email addresses from a given text file and saves them
    to another file.

    Args:
        input_filename (str): The name of the file to read from.
        output_filename (str): The name of the file to save the results to.
    """
    print(f"--- Starting Email Extractor ---")
    
    # --- 1. Define the Regular Expression for an Email ---
    # This pattern looks for strings that match the common email format.
    email_regex = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    
    found_emails = set() # Use a set to automatically handle duplicates.

    # --- 2. Read the Input File ---
    try:
        with open(input_filename, 'r') as file:
            content = file.read()
            # Find all strings in the content that match the email pattern.
            matches = re.findall(email_regex, content)
            for email in matches:
                found_emails.add(email)
        print(f"✅ Successfully read the file '{input_filename}'.")
    except FileNotFoundError:
        print(f"❌ Error: The file '{input_filename}' was not found. Please create it and add some text.")
        return # Exit the function if the file doesn't exist.
    except Exception as e:
        print(f"❌ An unexpected error occurred while reading the file: {e}")
        return

    # --- 3. Write the Extracted Emails to the Output File ---
    if not found_emails:
        print("ℹ️ No email addresses were found in the file.")
        return

    try:
        with open(output_filename, 'w') as file:
            for email in sorted(list(found_emails)): # Sort for consistent order.
                file.write(email + '\n')
        print(f"✅ Successfully extracted {len(found_emails)} unique email(s) to '{output_filename}'.")
    except Exception as e:
        print(f"❌ An unexpected error occurred while writing to the file: {e}")

# --- Run the script ---
if __name__ == "__main__":
    # You can change the file names here if you want.
    extract_emails_from_file()
