import qrcode

data = "1"

qr = qrcode.QRCode(
    version=1,  # Controls the size of the QR code (1 to 40)
    error_correction=qrcode.constants.ERROR_CORRECT_L, # Error correction level (L, M, Q, H)
    box_size=10, # Size of each 'box' (pixel) in the QR code
    border=4, # Thickness of the border around the QR code
)

qr.add_data(data)
qr.make(fit=True) # Ensure the QR code fits the data

img = qr.make_image(fill_color="black", back_color="white")

# Save the image
img.save("my_qrcode.png")
print("QR Code generated and saved as my_qrcode.png")



