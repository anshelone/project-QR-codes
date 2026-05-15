import base64
import zlib, lzma, bz2, brotli
import zstandard, lz4.frame
import segno
from pyzbar.pyzbar import decode
from PIL import Image

text = "Каждый элемент играет важную роль. Например, тихая зона позволяет избежать ошибок считывания, а коррекция ошибок делает QR код устойчивым к повреждениям до 30% площади кода при выборе максимального уровня H."
data = text.encode("utf-8")
#переводим изначальный текст в кодировку utf-8: text.encode("utf-8")
#сжимаем данные с помощью выбранный нами библиотек: #####.compress(text.encode("utf-8"))
#в результате сжатия появляются символы которые нельзя записать в алфавитно-цифровой версии Qr-кода. Например ; [ и другие
#для того чтобы исправить эту проблему мы перекодируем сжатый текст в кодировку base64: base64.b64encode(....)
a = zlib.compress(text.encode("utf-8"))
comp = base64.b64encode(zlib.compress(text.encode("utf-8"))).decode()
comp2 = base64.b64encode(lzma.compress(text.encode("utf-8"))).decode()
comp3 = base64.b64encode(bz2.compress(text.encode("utf-8"))).decode()
comp4 = base64.b64encode(brotli.compress(text.encode("utf-8"))).decode()
comp5 = base64.b64encode(zstandard.ZstdCompressor().compress(text.encode("utf-8"))).decode()
comp6 = base64.b64encode(lz4.frame.compress(text.encode("utf-8"))).decode()

print("Без сжатия: ",len(data), "Процент сжатия: ", 0)
print("Сжато zlib: ", len(comp), "Процент сжатия: ", 100 - 100*len(comp)/len(data))
print("Сжато lzma: ", len(comp2), "Процент сжатия: ", 100 - 100*len(comp2)/len(data))
print("Сжато bz2: ", len(comp3), "Процент сжатия: ", 100 - 100*len(comp3)/len(data))
print("Сжато brotli: ", len(comp4), "Процент сжатия: ", 100 - 100*len(comp4)/len(data))
print("Сжато zstandard: ", len(comp5), "Процент сжатия: ", 100 - 100*len(comp5)/len(data))
print("Сжато lz4: ", len(comp6), "Процент сжатия: ", 100 - 100*len(comp6)/len(data))
print()

qr = segno.make(data, error="m")
qr_comp = segno.make(comp, error="m")
qr_comp2 = segno.make(comp2, error="m")
qr_comp3 = segno.make(comp3, error="m")
qr_comp4 = segno.make(comp4, error="m")
qr_comp5 = segno.make(comp5, error="m")
qr_comp6 = segno.make(comp6, error="m")

print("Версии Qr-кода в зависимости от метода сжатия:")
print("Версия без предварительного сжатия: ", qr.version, "Количество пикселей: ", (21 + 4*(qr.version - 1)) ** 2)
print("Версия c сжатием с помощью библиотеки zlib: ",qr_comp.version, "Количество пикселей: ", (21 + 4*(qr_comp.version - 1)) ** 2)
print("Версия c сжатием с помощью библиотеки lzma: ", qr_comp2.version, "Количество пикселей: ", (21 + 4*(qr_comp2.version - 1)) ** 2)
print("Версия c сжатием с помощью библиотеки bz2: ", qr_comp3.version, "Количество пикселей: ", (21 + 4*(qr_comp3.version - 1)) ** 2)
print("Версия c сжатием с помощью библиотеки brotli: ", qr_comp4.version, "Количество пикселей: ", (21 + 4*(qr_comp4.version - 1)) ** 2)
print("Версия c сжатием с помощью библиотеки zstandard: ", qr_comp5.version, "Количество пикселей: ", (21 + 4*(qr_comp5.version - 1)) ** 2)
print("Версия c сжатием с помощью библиотеки lz4: ", qr_comp6.version, "Количество пикселей: ", (21 + 4*(qr_comp6.version - 1)) ** 2)
print()

qr.save("qr_default.png", scale=10)
qr_comp.save("qr_zlib.png", scale=10)
qr_comp2.save("qr_lzma.png", scale=10)
qr_comp3.save("qr_bz2.png", scale=10)
qr_comp4.save("qr_brotli.png", scale=10)
qr_comp5.save("qr_zstandard.png", scale=10)
qr_comp6.save("qr_lz4.png", scale=10)

img_default = Image.open("qr_default.png")
text_QrDefault = decode(img_default)[0].data.decode("utf-8")
print("Проверка целостности текста, после декодирования из QR-кода, созданного без сжатия:", True if len(text_QrDefault) == len(text) else False)

img_zlib = Image.open("qr_zlib.png")
a = decode(img_zlib)[0]
#decode(img) - применение функции библиотеки pyzbar для сканирования qr кода
#decode(img)[0].data - получение инфоормации записанной на qr-коде
#base64.b64decode(decode(img_zlib)[0].data) - так как информация в qr коде записана в формате b64 - нам необходимо ее декордировать
#получив декодированные из b64 данные - нам


#необходимо из разжать с помощью функции decompress и декодировать снова, но уже из формата образованного библиотекой сжатия
text_QrZlib = zlib.decompress(base64.b64decode(decode(img_zlib)[0].data)).decode()
print("Проверка целостности текста, после декодирования из QR-кода, созданного cо сжатием zlib:", True if len(text_QrZlib) == len(text) else False)

img_lzma = Image.open("qr_lzma.png")
text_Qrlzma = lzma.decompress(base64.b64decode(decode(img_lzma)[0].data)).decode()
print("Проверка целостности текста, после декодирования из QR-кода, созданного cо сжатием lzma:", True if len(text_Qrlzma) == len(text) else False)

img_bz2 = Image.open("qr_bz2.png")
text_Qrbz2 = bz2.decompress(base64.b64decode(decode(img_bz2)[0].data)).decode()
print("Проверка целостности текста, после декодирования из QR-кода, созданного cо сжатием bz2:", True if len(text_Qrbz2) == len(text) else False)

img_brotli = Image.open("qr_brotli.png")
text_QrBrotli = brotli.decompress(base64.b64decode(decode(img_brotli)[0].data)).decode()
print("Проверка целостности текста, после декодирования из QR-кода, созданного cо сжатием brotli:", True if len(text_QrBrotli) == len(text) else False)

img_zstandard = Image.open("qr_zstandard.png")
text_QrZstandard = zstandard.ZstdDecompressor().decompress(base64.b64decode(decode(img_zstandard)[0].data)).decode()
print("Проверка целостности текста, после декодирования из QR-кода, созданного cо сжатием zstandard:", True if len(text_QrZstandard) == len(text) else False)

img_lz4 = Image.open("qr_lz4.png")
text_Qrlz4 = lz4.frame.decompress(base64.b64decode(decode(img_lz4)[0].data)).decode()
print("Проверка целостности текста, после декодирования из QR-кода, созданного cо сжатием lz4:", True if len(text_Qrlz4) == len(text) else False)


