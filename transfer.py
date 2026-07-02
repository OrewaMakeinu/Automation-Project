import os#importing operating system
import struct#importing for packing/unpacking file size
from tqdm import tqdm#importing for making a progress bar
import platform
import subprocess
def send_file(conn,file_path):#function use to send a file through the socket connection 
    file_name = os.path.basename(file_path)#extracts only the file name from the complete path of recieved file
    file_size = os.path.getsize(file_path)#gets the total size of the file in bytes
    conn.send(file_name.encode())
    conn.recv(1024)
    conn.send(struct.pack("Q",file_size))
    progress = tqdm(total=file_size,unit="B",unit_scale=True,desc=file_name)
    with open(file_path,"rb") as file:
        while True:
            data=file.read(4096)
            if not data: 
                break

            conn.sendall(data)
            progress.update(len(data))
    progress.close()

def receive_file(conn,save_folder):
    file_name = conn.recv(1024).decode()
    conn.send(b"OK")
    file_size = struct.unpack("Q",conn.recv(8))[0]
    conn.send(struct.pack("Q",file_size))
    file_path = os.path.join(save_folder,file_name)
    progress = tqdm(total=file_size,unit="B",unit_scale=True,desc=file_name)
    with open(file_path,"wb") as file:
        received = 0
        while received < file_size:
            data = conn.recv(4096)
            if not data:
                break
            file.write(data)
            received += len(data)
            progress.update(len(data))
    progress.close()

    if platform.system() == "Windows":
        os.startfile(file_path)
    elif platform.system() == "Linux":
        subprocess.run(["xdg-open", file_path])
    elif platform.system() == "Darwin":
        subprocess.run(["open", file_path])



