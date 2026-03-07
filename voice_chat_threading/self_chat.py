# here, the host acts as both the sender and receiver
# when you run the script you notice a loopback effect

from vidstream import AudioSender, AudioReceiver
import threading, socket, time

ip = socket.gethostbyname(socket.gethostname())
print("The host's port is: ", {ip})
host_port = 7778

sender = AudioSender(ip, host_port)
receiver = AudioReceiver(ip, host_port)

sender_thread = threading.Thread(target=sender.start_stream)
receiver_thread = threading.Thread(target=receiver.start_server)

receiver_thread.start()
time.sleep(1)
sender_thread.start()

