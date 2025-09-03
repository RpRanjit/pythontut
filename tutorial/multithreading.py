# multithreading =Used to perform multiple tasks concurrently(multitasking)
#                 Good for I/O bound tasks like raeding files or fetching data from API  
#                 threding. Thread(target = my_function)

import threading
import time

def walk_dog():
    time.sleep(8)
    print("you finidsh walking the dog.")
def take_out_trash():
    time.sleep(3)
    print("you take out the trash.")
def get_mail():
    time.sleep(5)
    print("you get the mail.")

chore1 = threading.Thread(target= walk_dog)
chore1.start()
chore2 = threading.Thread(target= take_out_trash)
chore2.start()
chore3 = threading.Thread(target= get_mail)
chore3.start()


chore1.join()
chore2.join()
chore3.join()

print("All tasks is completed.")