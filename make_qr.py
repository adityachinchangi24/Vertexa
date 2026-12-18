"""Usage: python make_qr.py https://YOURNAME.github.io/REPO/   -> writes qr.png"""
import sys, qrcode
url = sys.argv[1]
img = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_Q, box_size=20, border=4)
img.add_data(url); img.make(fit=True)
img.make_image(fill_color="black", back_color="white").save("qr.png")
print("saved qr.png for", url)
