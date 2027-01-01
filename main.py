'''
using python library like qrcode to generate QR codes from a URL
'''

import qrcode

url = input("Enter the URL to generate QR code: ")
filename = input("Enter the filename to save the QR code: ")
if not filename.endswith('.png'):
    filename = filename+'.png'


img = qrcode.make(url)
img.save(filename)
