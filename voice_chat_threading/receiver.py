# this is a script to make the host machine act as an audio receiver.

from vidstream import AudioSender, AudioReceiver
import threading, socket, time

ip = socket.gethostbyname(socket.gethostname())
print("The host's port is: ", {ip})
host_port = 5556

receiver = AudioReceiver(ip, host_port)
receiver_thread = threading.Thread(target=receiver.start_server)
receiver_thread.start()
