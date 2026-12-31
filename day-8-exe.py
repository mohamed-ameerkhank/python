alphabets = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 
             'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']

text=input("Enter the original text you need to ENCRYPT:").upper()
shift=int(input("Enter the shift count you like to shift to ENCRYPT:"))
encrypted_word=""
def encrypt(original_text,shift_number):
    for letter in original_text:
        shifted_index=alphabets.index(letter)+shift_number
        shifted_index=shifted_index%len(alphabets)
        global encrypted_word
        encrypted_word+=alphabets[shifted_index]
    print(f"Encrypted word: {encrypted_word}")

encrypt(original_text=text,shift_number=shift)

decode_text=input("Enter the original text you need to DECODE:").upper()
decode_shift=int(input("Enter the shift count you like to shift to DECODE:"))
decode_word=""

def decrypt(original_text,shift_number):
    for letter in original_text:
        shifted_index=alphabets.index(letter)-shift_number
        shifted_index=shifted_index%len(alphabets)
        global decode_word
        decode_word+=alphabets[shifted_index]
    print(f"Decoded word: {decode_word}")

decrypt(original_text=decode_text,shift_number=decode_shift)

################FUNCTION CODE BELOW######################

# Modulo ensures the shifted index stays within the alphabet range (0–25), wrapping around when it exceeds the limit.

alphabets = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 
             'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']

print(len(alphabets))
encode_or_decode=input("Enter ENCODE or DECODE:").lower()
encrypted_word=""
decode_word=""
encrypt_text="";
encrypt_shift="";
decode_text="";
decode_shift="";

def encrypt_or_decode(original_text,shift_number,encode_or_decode):
    global encrypt_text;global encrypt_shift;global decode_text;global decode_shift
    
    if encode_or_decode == "encode":
        encrypt_text=input("Enter the original text you need to ENCRYPT:").upper()
        encrypt_shift=int(input("Enter the shift count you like to shift to ENCRYPT:"))
        for letter in encrypt_text:
            shifted_index=alphabets.index(letter)+encrypt_shift
            shifted_index=shifted_index%len(alphabets)
            global encrypted_word
            encrypted_word+=alphabets[shifted_index]
        print(f"Encrypted word: {encrypted_word}")
    
    if encode_or_decode == "decode":  
        decode_text=input("Enter the original text you need to DECODE:").upper()
        decode_shift=int(input("Enter the shift count you like to shift to DECODE:"))
        for letter in decode_text:
            shifted_index=alphabets.index(letter)-decode_shift
            shifted_index=shifted_index%len(alphabets)
            global decode_word
            decode_word+=alphabets[shifted_index]
        print(f"Decoded word: {decode_word}")
    else:print(f"!!!!!!You have neither entered ENCODE or DECODE value!!!!!!!!")
    
encrypt_or_decode(original_text=encrypt_text or decode_text,shift_number=encrypt_shift or decode_shift,encode_or_decode=encode_or_decode)

