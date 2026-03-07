from vidstream import AudioSender, AudioReceiver
import threading, socket, time

ip = socket.gethostbyname(socket.gethostname())
print(ip)
sender_port = 9998
receiver_port = 5556

sender = AudioSender(ip, sender_port)
receiver = AudioReceiver(ip, receiver_port)

sender_thread = threading.Thread(target=sender.start_stream)
receiver_thread = threading.Thread(target=receiver.start_server)

receiver_thread.start()
time.sleep(1)
sender_thread.start()

