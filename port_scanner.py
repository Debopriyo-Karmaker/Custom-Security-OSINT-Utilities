import socket
print("----Port Scanner----")
target=input("Enter Target IP/Domain: ")
open_ports=[]

for i in range(1,101):
    s=socket.socket()
    s.settimeout(0.5)

    res=s.connect_ex((target, i))

    if res==0:
        print(f"[Open] port-- {i}")
        open_ports.append(i)    

if not open_ports:
    print("No Open ports found in the range!! ")
    s.close()

