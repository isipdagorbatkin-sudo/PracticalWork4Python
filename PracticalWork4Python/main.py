import os
import time
from multiprocessing import Pool
from PIL import Image

# папка где лежат фотки
in_folder = "images"
# папка куда кидать готовые
out_folder = "cheski"

# если папок нет - создаем
if not os.path.exists(out_folder):
    os.mkdir(out_folder)

if not os.path.exists(in_folder):
    os.mkdir(in_folder)
    print("Я создал пустую папку images. Закинь туда свои jpg фотки и запусти код заново!")
    exit()

# ищем все фотки
photos = []
for f in os.listdir(in_folder):
    if f.lower().endswith((".jpg", ".jpeg", ".webp", ".png")):
        photos.append(f)

if len(photos) == 0:
    print("Фоток нет =(")
    exit()

# функция которая делает всю работу
def do_work(img_name):
    # тупо клеим пути
    in_path = in_folder + "/" + img_name
    out_path = out_folder + "/out_" + img_name
    
    img = Image.open(in_path)
    # крутим по часовой (с минусом значит по часовой)
    img = img.rotate(-90, expand=True)
    # меняем размер
    img = img.resize((800, 600), Image.LANCZOS)
    # делаем серым
    img = img.convert('L')
    
    # сохраняем
    img.save(out_path)

# для процессов на винде обязательно нужен этот кусок
if __name__ == '__main__':
    
    print("Начинаю обычную обработку...")
    start1 = time.time()
    for p in photos:
        do_work(p)
    end1 = time.time()
    print("Время без процессов:", end1 - start1, "секунд")

    print("Начинаю мультипроцессинг...")
    start2 = time.time()
    # запускаем пул
    with Pool() as p:
        p.map(do_work, photos)
    end2 = time.time()
    print("Время с процессами:", end2 - start2, "секунд")
