# This script makes the host machine act as a sender for audio

from vidstream import AudioSender, AudioReceiver
import threading, socket, time

ip = socket.gethostbyname(socket.gethostname())
print("The host's port is: ", {ip})
host_port = 9998

sender = AudioSender(ip, host_port)
sender_thread = threading.Thread(target=sender.start_stream)
sender_thread.start()

