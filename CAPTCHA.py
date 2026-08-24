import random
import string
from captcha.image import ImageCaptcha

l = int(input("Enter CAPTCHA length: "))

captcha = ""

image = ImageCaptcha()

for i in range(l):
   
    if i % 4 == 0:
        r1 = random.choice(string.ascii_lowercase)
        captcha = captcha + r1


    elif i % 4 == 1:
        r2 = random.choice(string.ascii_uppercase)
        captcha = captcha + r2


    elif i % 4 == 2:
        r3 = random.randint(0, 9)
        captcha = captcha + str(r3)


    elif i % 4 == 3:
        r4 = random.choice(["@", "#", "$", "%", "&", "!"])
        captcha = captcha + r4


print("Generated CAPTCHA:", captcha)
image.write(captcha, 'out.png')

user_captcha = input("Enter CAPTCHA: ")


if user_captcha == captcha:
    print("CAPTCHA Verified Successfully!")
else:
    print("Incorrect CAPTCHA!")
