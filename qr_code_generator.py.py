from tkinter import Tk, Label, Entry, Button, messagebox, Toplevel
from tkinter.filedialog import asksaveasfilename, askdirectory
from PIL import Image, ImageTk
import qrcode
import os
from urllib.parse import urlparse

window = Tk()
window.title("QRCode Generator")
window.geometry("500x450")

window.grid_columnconfigure(0, weight=1)
window.grid_columnconfigure(1, weight=1)
window.grid_columnconfigure(2, weight=1)
window.grid_rowconfigure(0, weight=1)
window.grid_rowconfigure(1, weight=1)

qr_image = None
qr_photo = None
file_path = ""

def generator_button_clicked():
    global qr_image
    global qr_photo
    try:
        url = url_entry.get()
        parsed_url = urlparse(url)
        if parsed_url.scheme not in ("http", "https") or not parsed_url.netloc:
            messagebox.showerror("Invalid URL", "Enter valid URL.")
            return

        qr_image = qrcode.make(url)

        qr_photo = ImageTk.PhotoImage(qr_image)
        qr_label.config(image=qr_photo)
        qr_label.image = qr_photo

    except Exception as exception:
        messagebox.showerror("Failed", exception.args[0])
    else:
        messagebox.showinfo("Done", "QRCode Generated.")

    save_Button.grid(row=2, column=2, pady=(0,10), padx=10, sticky="ew")

def seve_Button_clicked():
    global qr_image
    global file_path

    def browse_Button_clicked():
        file_path = asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG files", ".png")],
            initialfile="QRCode.png")
        path_Entry.delete(0, "end")
        path_Entry.insert(0, file_path)

    def save2_Button_clicked():
        try:
            if os.path.isdir(os.path.dirname(path_Entry.get())) == True:
                qr_image.save(path_Entry.get())
                messagebox.showinfo("Done", "QRCode saved successfully.")
            elif os.path.isdir(os.path.dirname(path_Entry.get())) == False:
                messagebox.showerror("Failed", "enter correct path.")
        except Exception as exception:
            messagebox.showerror("Failed", "enter correct path.")
        else:
            if os.path.exists(path_Entry.get()) == True:
                save_window.destroy()


    save_window = Toplevel(window)
    save_window.title("")
    save_window.geometry("550x150")

    save_window.grid_columnconfigure(0, weight=1)
    save_window.grid_columnconfigure(1, weight=1)
    save_window.grid_columnconfigure(2, weight=1)

    path_Label = Label(save_window, text="save as :")
    path_Label.grid(row=0, column=0, padx=10, pady=10, sticky="e")

    path_Entry = Entry(save_window, width=50)
    path_Entry.grid(row=0, column=1, padx=(0,10), pady=10, sticky="ew")

    browse_Button = Button(save_window, text="Browse",command=browse_Button_clicked)
    browse_Button.grid(row=0, column=2, pady=10, padx=(0,10), sticky="w")

    save2_Button = Button(save_window, text="Save",command=save2_Button_clicked)
    save2_Button.grid(row=1, column=1, pady=(0,10), padx=10,)

url_label = Label(window, text="URL")
url_label.grid(row=0, column=0, pady=10, padx=10, sticky="en")

url_entry = Entry(window)
url_entry.grid(row=0, column=1, pady=10, padx=(0, 10), sticky="enw")

generator_button = Button(window, text="Generate", command=generator_button_clicked)
generator_button.grid(row=0, column=2, pady=10, padx=(0, 10), sticky="nw")

qr_label = Label(window)
qr_label.grid(row=1, column=0, columnspan=3, pady=(0,10), padx=10, sticky="ew")

save_Button = Button(window, text="Save", command=seve_Button_clicked)

window.mainloop()