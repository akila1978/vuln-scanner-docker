import customtkinter as ctk
import subprocess
import threading
import re
from tkinter import filedialog

# =======================================================
# COLOR PALETTE (Cyberpunk Theme)
# =======================================================
BG_VOID = "#030508"
BG_PANEL = "#080e16"
BG_CARD = "#0a1220"
ACCENT_CYAN = "#00d4ff"
ACCENT_GREEN = "#00ff88"
ACCENT_RED = "#ff3355"
ACCENT_ORANGE = "#ff8c00"
BORDER_COLOR = "#0d2535"
TEXT_PRIMARY = "#e0f0ff"
TEXT_DIM = "#6a8fa8"

class AdvancedVulnScanner(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("VULNSCANNER - Dockerized Security Intelligence")
        self.geometry("1100x750")
        self.configure(fg_color=BG_VOID)
        
        self.container_name = "vuln-scanner-active"
        self.is_scanning = False
        self.open_ports = 0
        self.vulns = 0
        
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(1, weight=1)

        # ---------------------------------------------------
        # 1. HEADER
        # ---------------------------------------------------
        self.header = ctk.CTkFrame(self, height=60, fg_color=BG_PANEL, corner_radius=0, border_width=0, border_color=BORDER_COLOR)
        self.header.grid(row=0, column=0, columnspan=2, sticky="ew")
        
        self.logo_label = ctk.CTkLabel(self.header, text="🛡️ VULNSCANNER", font=ctk.CTkFont(family="Consolas", size=20, weight="bold"), text_color=ACCENT_CYAN)
        self.logo_label.pack(side="left", padx=20, pady=15)
        
        self.version_label = ctk.CTkLabel(self.header, text="v2.0 | DOCKERIZED ENGINE", font=ctk.CTkFont(size=10), text_color=TEXT_DIM)
        self.version_label.pack(side="left", padx=10, pady=20)

        self.status_frame = ctk.CTkFrame(self.header, fg_color="transparent")
        self.status_frame.pack(side="right", padx=20, pady=10)
        
        ctk.CTkLabel(self.status_frame, text="🟢 DOCKER READY", font=ctk.CTkFont(size=11, weight="bold"), text_color=ACCENT_GREEN).pack(side="left", padx=15)

        # ---------------------------------------------------
        # 2. LEFT SIDEBAR
        # ---------------------------------------------------
        self.sidebar = ctk.CTkFrame(self, width=320, fg_color=BG_PANEL, corner_radius=0, border_width=1, border_color=BORDER_COLOR)
        self.sidebar.grid(row=1, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)
        
        # Target Input
        ctk.CTkLabel(self.sidebar, text="> SCAN TARGET", font=ctk.CTkFont(size=11, weight="bold"), text_color=ACCENT_CYAN).pack(anchor="w", padx=20, pady=(25, 5))
        self.ip_entry = ctk.CTkEntry(self.sidebar, placeholder_text="192.168.1.1 or example.com", height=40, fg_color=BG_CARD, border_color=BORDER_COLOR, text_color=TEXT_PRIMARY)
        self.ip_entry.pack(fill="x", padx=20, pady=5)

        # Intensity
        ctk.CTkLabel(self.sidebar, text="> SCAN INTENSITY", font=ctk.CTkFont(size=11, weight="bold"), text_color=ACCENT_CYAN).pack(anchor="w", padx=20, pady=(20, 5))
        self.mode_selector = ctk.CTkSegmentedButton(self.sidebar, values=["⚡ QUICK", "🔍 STANDARD", "🔥 DEEP"], selected_color=ACCENT_CYAN, selected_hover_color="#00aacc", unselected_color=BG_CARD)
        self.mode_selector.pack(fill="x", padx=20, pady=5)
        self.mode_selector.set("🔍 STANDARD")
        
        # Action Buttons
        self.btn_start = ctk.CTkButton(self.sidebar, text="▶ INITIATE SCAN", height=45, fg_color=ACCENT_CYAN, text_color="black", font=ctk.CTkFont(weight="bold", size=13), hover_color="#00b5d9", command=self.start_scan_thread)
        self.btn_start.pack(fill="x", padx=20, pady=(30, 10))
        
        self.btn_stop = ctk.CTkButton(self.sidebar, text="■ FORCE STOP", height=40, fg_color="transparent", border_width=1, border_color=ACCENT_RED, text_color=ACCENT_RED, hover_color="#3d0c15", command=self.stop_scan, state="disabled")
        self.btn_stop.pack(fill="x", padx=20, pady=0)

        self.btn_export = ctk.CTkButton(self.sidebar, text="⬇ EXPORT REPORT", height=40, fg_color=BG_CARD, border_width=1, border_color=BORDER_COLOR, text_color=TEXT_PRIMARY, hover_color="#1a2b42", command=self.export_report)
        self.btn_export.pack(fill="x", padx=20, pady=(10, 0))

        # Live Statistics
        ctk.CTkLabel(self.sidebar, text="> LIVE STATISTICS", font=ctk.CTkFont(size=11, weight="bold"), text_color=ACCENT_CYAN).pack(anchor="w", padx=20, pady=(30, 10))
        
        self.stats_grid = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        self.stats_grid.pack(fill="x", padx=20)
        self.stats_grid.grid_columnconfigure((0, 1), weight=1)
        
        self.card_ports = ctk.CTkFrame(self.stats_grid, fg_color=BG_CARD, border_width=1, border_color=BORDER_COLOR, corner_radius=6)
        self.card_ports.grid(row=0, column=0, padx=(0, 5), pady=5, sticky="ew")
        self.val_ports = ctk.CTkLabel(self.card_ports, text="0", font=ctk.CTkFont(size=24, weight="bold"), text_color=ACCENT_CYAN)
        self.val_ports.pack(pady=(10, 0))
        ctk.CTkLabel(self.card_ports, text="OPEN PORTS", font=ctk.CTkFont(size=9)).pack(pady=(0, 10))
        
        self.card_vulns = ctk.CTkFrame(self.stats_grid, fg_color=BG_CARD, border_width=1, border_color=BORDER_COLOR, corner_radius=6)
        self.card_vulns.grid(row=0, column=1, padx=(5, 0), pady=5, sticky="ew")
        self.val_vulns = ctk.CTkLabel(self.card_vulns, text="0", font=ctk.CTkFont(size=24, weight="bold"), text_color=ACCENT_RED)
        self.val_vulns.pack(pady=(10, 0))
        ctk.CTkLabel(self.card_vulns, text="VULNERABILITIES", font=ctk.CTkFont(size=9)).pack(pady=(0, 10))

        self.card_status = ctk.CTkFrame(self.stats_grid, fg_color=BG_CARD, border_width=1, border_color=BORDER_COLOR, corner_radius=6)
        self.card_status.grid(row=1, column=0, columnspan=2, pady=(5, 0), sticky="ew")
        self.val_status = ctk.CTkLabel(self.card_status, text="IDLE", font=ctk.CTkFont(size=14, weight="bold"), text_color=ACCENT_ORANGE)
        self.val_status.pack(pady=10)

        # ---------------------------------------------------
        # 3. MAIN CONTENT (Terminal Only)
        # ---------------------------------------------------
        self.main_content = ctk.CTkFrame(self, fg_color=BG_VOID, corner_radius=0)
        self.main_content.grid(row=1, column=1, sticky="nsew", padx=10, pady=10)
        
        self.terminal_header = ctk.CTkLabel(self.main_content, text=">_ TERMINAL OUTPUT", font=ctk.CTkFont(family="Consolas", size=14, weight="bold"), text_color=TEXT_DIM)
        self.terminal_header.pack(anchor="w", padx=10, pady=(5, 10))

        self.terminal = ctk.CTkTextbox(self.main_content, fg_color="#020608", text_color="#7adfbb", font=("Consolas", 13), wrap="none", border_width=1, border_color=BORDER_COLOR)
        self.terminal.pack(fill="both", expand=True, padx=5, pady=5)
        self.terminal.insert("1.0", "Awaiting Target...\nConfigure scan parameters and initiate.\n")

    # =======================================================
    # LOGIC FUNCTIONS
    # =======================================================
    def start_scan_thread(self):
        raw_input = self.ip_entry.get().strip()
        if not raw_input:
            self.terminal.insert(ctk.END, "\n[!] System Error: Target IP/URL is required.\n")
            return
            
        target = raw_input.replace("http://", "").replace("https://", "").split("/")[0]
        
        self.is_scanning = True
        self.open_ports = 0
        self.vulns = 0
        
        self.btn_start.configure(state="disabled", fg_color="#0066aa")
        self.btn_stop.configure(state="normal", fg_color="#3d0c15")
        self.val_status.configure(text="SCANNING...", text_color=ACCENT_CYAN)
        self.val_ports.configure(text="0")
        self.val_vulns.configure(text="0")
        
        self.terminal.delete("1.0", ctk.END)
        self.terminal.insert(ctk.END, f"[*] Initializing Security Protocol...\n[*] Target locked: {target}\n" + "-"*50 + "\n")
        
        threading.Thread(target=self.run_docker_scan, args=(target,), daemon=True).start()

    def run_docker_scan(self, target):
        subprocess.run(["docker", "rm", "-f", self.container_name], capture_output=True)
        cmd = ["docker", "run", "--rm", "--name", self.container_name, "vuln-scanner", target]
        self.scan_process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding='utf-8')
        
        for line in self.scan_process.stdout:
            if not self.is_scanning: break
            
            self.terminal.insert(ctk.END, line)
            self.terminal.see(ctk.END)
            
            if re.search(r"PORT \d+", line) and "open" in line.lower():
                self.open_ports += 1
                self.val_ports.configure(text=str(self.open_ports))
            
            if "> " in line and ":" in line:
                self.vulns += 1
                self.val_vulns.configure(text=str(self.vulns))

        self.scan_process.wait()
        
        if self.is_scanning:
            self.terminal.insert(ctk.END, "\n[✓] Scan Execution Completed Successfully.\n")
            self.val_status.configure(text="COMPLETED", text_color=ACCENT_GREEN)
            self.finish_scan_ui()

    def stop_scan(self):
        if self.is_scanning:
            self.is_scanning = False
            self.terminal.insert(ctk.END, "\n\n[🛑] OVERRIDE ACCEPTED: Terminating Docker Container...\n")
            subprocess.run(["docker", "rm", "-f", self.container_name], capture_output=True)
            self.val_status.configure(text="ABORTED", text_color=ACCENT_RED)
            self.finish_scan_ui()

    def finish_scan_ui(self):
        self.btn_start.configure(state="normal", fg_color=ACCENT_CYAN)
        self.btn_stop.configure(state="disabled", fg_color="transparent")

    def export_report(self):
        data = self.terminal.get("1.0", ctk.END).strip()
        
        if len(data) < 50:
            return
            
        file_path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text Files", "*.txt")], title="Save Security Report")
        
        if file_path:
            with open(file_path, "w", encoding="utf-8") as f:
                f.write("="*60 + "\n")
                f.write("VULNSCANNER - SECURITY INTELLIGENCE REPORT\n")
                f.write("="*60 + "\n\n")
                f.write("--- TERMINAL RAW OUTPUT ---\n")
                f.write(data + "\n")
                
            self.terminal.insert(ctk.END, f"\n[✓] Report Exported Successfully to:\n    {file_path}\n")
            self.terminal.see(ctk.END)

if __name__ == "__main__":
    app = AdvancedVulnScanner()
    app.mainloop()