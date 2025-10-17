# from PIL import Image, ImageDraw, ImageFont
# import random
# import pytesseract

# # تولید کپچا ساده
# def generate_captcha(text="1234"):
#     img = Image.new('RGB', (150, 60), color=(255, 255, 255))
#     d = ImageDraw.Draw(img)
#     font = ImageFont.load_default()
#     d.text((10,10), text, font=font, fill=(0,0,0))
#     img.save("captcha.png")
#     return img

# # ساخت کپچا
# captcha_text = str(random.randint(1000, 9999))
# generate_captcha(captcha_text)

# # OCR برای خواندن کپچا
# result = pytesseract.image_to_string(Image.open("captcha.png"))
# print("اصل کپچا:", captcha_text)
# print("خروجی OCR:", result)
