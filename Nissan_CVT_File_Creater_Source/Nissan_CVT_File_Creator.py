import tkinter as tk
from tkinter import filedialog, PhotoImage
import csv, webbrowser
import os
import sys


# This is FREE Open Source Created by AutoDiagYT 

root = tk.Tk()


base_path = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))

try:
    root.iconbitmap(os.path.join(base_path, "ADP_Icon.ico")) 
except Exception as e:
    print(f"Error loading icon: {e}")

try:
    image_path = PhotoImage(file=os.path.join(base_path, "youtube cover.gif"))
except Exception as e:
    print(f"Error loading background image: {e}")

bg_image = tk.Label(root, image=image_path)
bg_image.place(relheight=1, relwidth=1)

root.geometry("896x504")
root.title("Nissan CVT Creator Tool")

def generate_text():
    input_text = textbox1.get("1.0", tk.END).strip()

    if len(input_text) < 356:
        error_message = "Error: Check QR Code is Copied Correctly."
        textbox2.delete("1.0", tk.END)  
        textbox2.insert(tk.END, error_message)
    else:   
        part1 = input_text[288:302] 
        part2 = input_text[0:260] 

        output_text = f"{part1},{part2}"

        textbox2.delete("1.0", tk.END)
        textbox2.insert(tk.END, output_text)

        try:
            ascii_text = bytes.fromhex(part1).decode('ascii')
            textbox3.delete("1.0", tk.END) 
            textbox3.insert(tk.END, ascii_text) 
        except ValueError:
            print("Error: Invalid hex data in part1.")
            ascii_text = ""  
            textbox3.delete("1.0", tk.END)  

def save_to_csv():
    output_text = textbox2.get("1.0", tk.END).strip()
    ascii_output = textbox3.get("1.0", tk.END).strip()  
    file_name = f'FKK2_IP_INF_{ascii_output}.csv' if ascii_output else 'FKK2_IP_INF_default.csv'
    
    file_path = filedialog.asksaveasfilename(
        initialfile=file_name,
        defaultextension=".csv",
        filetypes=[("CSV files", "*.csv"),
                   ("All files", "*.*")],
        title="Save as" 
    )

    if file_path:
        try:
            values = output_text.split(',')
            if len(values) == 2:
                with open(file_path, mode='w', newline='') as file:
                    writer = csv.writer(file)
                    writer.writerow([values[0].strip(), values[1].strip()])
                print(f"Data saved to {file_path}")
            else:
                textbox2.delete("1.0", tk.END)
                textbox2.insert(tk.END, "Error: Output format incorrect.")
        except Exception as e:
            print(f"Error saving file: {e}")
            textbox2.delete("1.0", tk.END)
            textbox2.insert(tk.END, "Error saving file.")

def open_link():
    webbrowser.open("https://youtube.com/@autodiagyt")


label = tk.Label(root, text="Paste QR Code Data", font=('arial', 16), bg="black", fg="#0bbd3b")
label.pack(padx=5, pady=5)

textbox1 = tk.Text(root, height=5, width=80, font=('arial', 8), bg="#343835", fg="#0bbd3b")
textbox1.pack(padx=10, pady=5)

label = tk.Label(root, text="Generated File", font=('arial', 16), bg="black", fg="#0bbd3b")
label.pack(padx=10, pady=5)

textbox2 = tk.Text(root, height=4, width=80, font=('arial', 8), bg="#343835", fg="#0bbd3b")
textbox2.pack(padx=10, pady=5)

button1 = tk.Button(root, text="Generate", font=('arial', 16), bg="#0bbd3b", fg="black", command=generate_text)
button1.pack(padx=10, pady=5)

label3 = tk.Label(root, text="Serial Number", font=('arial', 16), bg="black", fg="#0bbd3b")
label3.pack(padx=10, pady=5)

textbox3 = tk.Text(root, height=1, width=12, font=('arial', 12), bg="#343835", fg="#0bbd3b")
textbox3.pack(padx=10, pady=5)

button2 = tk.Button(root, text="Save", font=('arial', 16), bg="#0bbd3b", fg="black", command=save_to_csv)
button2.pack(padx=10, pady=5)

button3 = tk.Button(root, text="AutoDiagYT", font=('arial',16), bg="#0bbd3b", fg="black", command=open_link)
button3.pack(padx=10,pady=15)

root.mainloop()