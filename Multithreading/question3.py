# Q3. Execute multiple tasks

# Create three functions:
# - download_file() – prints Downloading file.
# - play_music() – prints Playing music.
# - send_email() – prints Sending email.
# Execute all three functions using separate threads.

from threading import Thread
class Three:
    def download_files(self):
        print("Downloading the files")
    
    def paly_music(self):
        print("Playing music")
    
    def send_email (self):
        print("Sending emails ")

t  = Three()

t1= Thread(target = t.download_files)
t2 = Thread(target= t.paly_music)
t3 = Thread(target = t.send_email)

t1.start()
t2.start()
t3.start()


