import qrcode

# Data to encode
data = "https://alexandre-hergaux-resume.w3spaces.com/index.html"

# Create QR code instance
qr = qrcode.QRCode(version=1, box_size=10, border=5)

qr.add_data(data)
qr.make(fit=True)

# Create image
img = qr.make_image(fill="black", back_color="white")
img.save("my_qrcode.png")
