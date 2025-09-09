import qrcode

text = input("Enter text to convert in the QR code: ")
filename = input("Entr the file to save the qrcode: ")

def generate_qr_code(text,filename):
    image_qrcode = qrcode.make(text)

    image_qrcode.save(filename)






generate_qr_code(text,filename)