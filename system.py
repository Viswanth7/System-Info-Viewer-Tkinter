import tkinter as tk
from tkinter import messagebox, filedialog
import psutil
import platform
import datetime
import socket
import os
import subprocess
import traceback

class SystemInfoViewer(tk.Frame):
    def __init__(self, root):
        super().__init__(root)
        self.root = root
        self.root.title("System Info Viewer")
        self.root.geometry("1000x700")
        self.pack(fill="both", expand=True)

        self.create_widgets()
        self.auto_update()

    def create_widgets(self):
        try:
            tk.Label(self, text="System Info Viewer", font=("Calibri", 36, "bold")).pack(pady=15)
        except Exception:
            print("Rare: Title label crash")

        # Output Box
        try:
            self.output = tk.Text(self, width=65, height=20, font=("Consolas", 22, "bold"), border=4, relief="solid")
            self.output.pack(pady=20)
        except tk.TclError:
            self.output = tk.Text(self, width=50, height=18, font=("Calibri", 20))
        except Exception:
            print("Rare: Output box render fail")

        # Buttons
        try:
            btn_frame = tk.Frame(self)
            btn_frame.pack()
            tk.Button(btn_frame, text="Refresh", font=("Calibri", 18,"bold"), command=self.update_info).grid(row=0, column=0, padx=15)
            tk.Button(btn_frame, text="Save Report", font=("Calibri", 18), command=self.save_report).grid(row=0, column=1, padx=15)
            tk.Button(btn_frame, text="Load Report", font=("Calibri", 18), command=self.load_report).grid(row=0, column=2, padx=15)
        except Exception:
            print("Rare: Button render crash")

    def update_info(self):
        try:
            self.output.delete(1.0, "end")
            self.output.insert("end", self.get_system_data())
        except Exception as e:
            messagebox.showerror("Rare Update Error", str(e))
            print(traceback.format_exc())

    def get_system_data(self):
        report = ""
        report += "🧬 DETAILED SYSTEM REPORT\n"
        report += "-"*40 + "\n"

        # System Name
        try:
            report += f"System Name: {socket.gethostname()}\n"
        except socket.error:
            report += "System Name: Rare socket failure\n"
        except Exception:
            report += "System Name: Ultra rare failure\n"

        # Processor
        try:
            processor = platform.processor()
            if not processor:
                raise ValueError("Empty Processor name")
            report += f"Processor: {processor}\n"
        except ValueError:
            report += "Processor: Unsupported or empty value\n"
        except Exception:
            report += "Processor: Rare failure\n"

        # OS Details
        try:
            report += f"OS: {platform.system()} {platform.release()}\n"
        except Exception:
            report += "OS: Rare failure\n"

        # Version build
        try:
            report += f"Version Build: {platform.version()}\n"
        except Exception:
            report += "Version Build: Rare case fail\n"

        # Architecture
        try:
            arch = platform.architecture()[0]
            report += f"Architecture: {arch}\n\n"
        except IndexError:
            report += "Architecture: Index Error hit (rare)\n\n"
        except Exception:
            report += "Architecture: Unknown rare fail\n\n"

        # CPU Usage
        try:
            report += f"CPU Usage: {psutil.cpu_percent()}%\n"
        except Exception:
            report += "CPU Usage: failed rare\n"

        # RAM Usage + Free
        try:
            vm = psutil.virtual_memory()
            report += f"RAM Usage: {vm.percent}% | Free: {round(vm.available/1e9, 2)} GB\n"
        except ZeroDivisionError:
            report += "RAM Free: 0 division extreme rare!\n"
        except Exception:
            report += "RAM Usage: failed rare\n"

        # Disk Usage + Free
        try:
            d = psutil.disk_usage('/')
            report += f"Disk Usage: {d.percent}% | Free: {round(d.free/1e9, 2)} GB\n"
        except PermissionError:
            report += "Disk Access: Permission lock rare case\n"
        except Exception:
            report += "Disk Usage: failed ultra rare\n"

        # Battery
        try:
            battery = psutil.sensors_battery()
            if battery is None:
                raise OSError("No battery sensor detected")
            report += f"Battery: {battery.percent}% | {'Charging ⚡' if battery.power_plugged else 'Not Charging ❌'}\n"
        except OSError:
            report += "Battery: Not supported on this device\n"
        except KeyError:
            report += "Battery: Key missing rare!\n"
        except Exception:
            report += "Battery: Ultra rare fail\n"

        # Python Version
        try:
            report += f"\nPython Version: {platform.python_version()}\n"
        except Exception:
            report += "\nPython Version: Rare fail block\n"

        # IP Check rare block
        try:
            ip = socket.gethostbyname(socket.gethostname())
            report += f"Local IP: {ip}\n"
        except socket.gaierror:
            report += "Local IP: DNS rare fail\n"
        except Exception:
            report += "Local IP: Unknown rare fail\n"

        # Time
        try:
            report += f"\nCurrent Time: {datetime.datetime.now().strftime('%d %b %Y | %I:%M:%S %p')}\n"
        except Exception:
            report += "Time Fetch: extremely rare fail\n"

        # Uptime rare block
        try:
            uptime = datetime.datetime.now() - datetime.datetime.fromtimestamp(psutil.boot_time())
            report += f"System Uptime: {uptime}\n"
        except Exception:
            report += "Uptime: rare fail\n"

        # Shell test extremely rare
        try:
            out = subprocess.check_output("echo System Running Smooth ✅", shell=True)
            report += f"\nShell Test: {out.decode().strip()}\n"
        except UnicodeDecodeError:
            report += "\nShell decode: Unicode rare fail\n"
        except subprocess.SubprocessError:
            report += "\nShell test: Rare subprocess error\n"
        except Exception:
            report += "\nShell Test: Ultra rare fail\n"

        report += "-"*40 + "\nReport End ✅"

        return report

    def auto_update(self):
        try:
            self.update_info()
            self.root.after(3000, self.auto_update)
        except RecursionError:
            print("Rare: Recursion limit avoided")
        except MemoryError:
            print("Rare: Memory spike miss")
        except Exception:
            print("Ultra rare scheduling fail")

    def save_report(self):
        try:
            file = filedialog.asksaveasfilename(defaultextension=".txt")
            if not file:
                return
            with open(file, "w") as f:
                f.write(self.output.get(1.0, "end"))
            messagebox.showinfo("Saved", "Report saved locally ✅")
        except PermissionError:
            messagebox.showerror("Rare Save Error", "Permission denied!")
        except Exception:
            messagebox.showerror("Save Error", traceback.format_exc())

    def load_report(self):
        try:
            file = filedialog.askopenfilename()
            if not file:
                return
            with open(file, "r") as f:
                content = f.read()

            win = tk.Toplevel(self.root)
            win.geometry("700x400")
            txt = tk.Text(win, font=("Consolas", 14))
            txt.pack(fill="both", expand=True)
            txt.insert("end", content)
            txt.config(state="disabled")
        except FileNotFoundError:
            messagebox.showerror("Rare Load Error", "File not found!")
        except Exception:
            messagebox.showerror("Load Error", traceback.format_exc())


if __name__ == "__main__":
    root = tk.Tk()
    try:
        app = SystemInfoViewer(root)
        root.mainloop()
    except KeyboardInterrupt:
        print("Program stopped by user")
    except Exception as e:
        print("Fatal Rare Case:", e)
