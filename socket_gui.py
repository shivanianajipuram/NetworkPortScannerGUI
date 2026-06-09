import socket
import threading
import nmap
import customtkinter as ctk
from tkinter import messagebox
from datetime import datetime


# GUI SETTINGS

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Advanced Network Port Scanner")
app.geometry("900x650")


# FUNCTIONS

def start_scan():
    target = target_entry.get()
    start_port = start_port_entry.get()
    end_port = end_port_entry.get()

    if not target or not start_port or not end_port:
        messagebox.showerror("Error", "Please fill all fields")
        return

    output_box.delete("1.0", "end")

    thread = threading.Thread(
        target=scan_ports,
        args=(target, int(start_port), int(end_port))
    )

    thread.daemon = True
    thread.start()

def scan_ports(target, start_port, end_port):

    output_box.insert("end", "\n==============================\n")
    output_box.insert("end", " ADVANCED NETWORK PORT SCANNER\n")
    output_box.insert("end", "==============================\n\n")

    output_box.insert("end", f"Target       : {target}\n")
    output_box.insert("end", f"Port Range   : {start_port}-{end_port}\n")
    output_box.insert("end", f"Started Time : {datetime.now()}\n\n")

   
    # SOCKET SCAN
    for port in range(start_port, end_port + 1):
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.5)

            result = s.connect_ex((target, port))

            if result == 0:

                try:
                    service = socket.getservbyport(port)
                except:
                    service = "Unknown"

                try:
                    http_request = b"GET / HTTP/1.1\r\nHost: localhost\r\n\r\n"
                    s.send(http_request)

                    banner = s.recv(1024).decode(errors="ignore").strip()

                except:
                    banner = "No Banner"

                output_box.insert(
                    "end",
                    f"[OPEN] Port {port}\n"
                )

                output_box.insert(
                    "end",
                    f"Service : {service}\n"
                )

                output_box.insert(
                    "end",
                    f"Banner  : {banner}\n\n"
                )

            s.close()

        except:
            pass

   
    # NMAP SCAN
    output_box.insert("end", "\nRunning Nmap Service Detection...\n\n")

    try:
        scanner = nmap.PortScanner(
    nmap_search_path=(
        r"C:\Program Files (x86)\Nmap\nmap.exe",
    )
    )

        scanner.scan(
            target,
            f"{start_port}-{end_port}",
            arguments="-sV"
        )

        for host in scanner.all_hosts():

            output_box.insert("end", f"Host : {host}\n")
            output_box.insert("end", f"State: {scanner[host].state()}\n\n")

            for proto in scanner[host].all_protocols():

                ports = scanner[host][proto].keys()

                for port in ports:

                    service = scanner[host][proto][port]['name']
                    product = scanner[host][proto][port]['product']
                    version = scanner[host][proto][port]['version']
                    state = scanner[host][proto][port]['state']

                    output_box.insert(
                        "end",
                        f"Port    : {port}\n"
                    )

                    output_box.insert(
                        "end",
                        f"Service : {service}\n"
                    )

                    output_box.insert(
                        "end",
                        f"Product : {product}\n"
                    )

                    output_box.insert(
                        "end",
                        f"Version : {version}\n"
                    )

                    output_box.insert(
                        "end",
                        f"State   : {state}\n\n"
                    )

    except Exception as e:
        output_box.insert("end", f"Nmap Error: {e}\n")

    output_box.insert("end", "\nScan Completed.\n")
    output_box.insert("end", f"Finished Time : {datetime.now()}\n")


# TITLE

title = ctk.CTkLabel(
    app,
    text="Advanced Network Port Scanner",
    font=("Arial", 28, "bold")
)

title.pack(pady=20)


# INPUT FRAME

frame = ctk.CTkFrame(app)
frame.pack(pady=10, padx=20, fill="x")

# Target
target_label = ctk.CTkLabel(frame, text="Target IP / Host")
target_label.grid(row=0, column=0, padx=10, pady=10)

target_entry = ctk.CTkEntry(frame, width=250)
target_entry.grid(row=0, column=1, padx=10)

# Start Port
start_port_label = ctk.CTkLabel(frame, text="Start Port")
start_port_label.grid(row=1, column=0, padx=10, pady=10)

start_port_entry = ctk.CTkEntry(frame, width=250)
start_port_entry.grid(row=1, column=1)

# End Port
end_port_label = ctk.CTkLabel(frame, text="End Port")
end_port_label.grid(row=2, column=0, padx=10, pady=10)

end_port_entry = ctk.CTkEntry(frame, width=250)
end_port_entry.grid(row=2, column=1)


# BUTTON
scan_button = ctk.CTkButton(
    app,
    text="Start Scan",
    command=start_scan,
    width=200,
    height=40,
    font=("Arial", 18, "bold")
)

scan_button.pack(pady=20)

#output
output_box = ctk.CTkTextbox(
    app,
    width=850,
    height=350,
    font=("Consolas", 14)
)

output_box.pack(pady=10)
#run app
app.mainloop()