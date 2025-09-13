import os
import shutil
import tkinter as tk
from tkinter import filedialog, scrolledtext, messagebox

# Dicionário de categorias
folders = {
    "Imagens": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Documentos": [".pdf", ".doc", ".docx", ".txt", ".xls", ".xlsx"],
    "Vídeos": [".mp4", ".avi", ".mov", ".mkv"],
    "Áudios": [".mp3", ".wav", ".aac"],
    "Compactados": [".zip", ".rar", ".7z"],
    "Outros": []  # qualquer extensão que não se encaixar
}

def format_size(size_bytes):
    """Converte bytes em KB ou MB para leitura humana."""
    if size_bytes < 1024:
        return f"{size_bytes} B"
    elif size_bytes < 1024**2:
        return f"{size_bytes/1024:.2f} KB"
    else:
        return f"{size_bytes/1024**2:.2f} MB"

def organizar_pasta(base_path, log_box):
    # Criar as subpastas caso não existam
    for folder in folders:
        path = os.path.join(base_path, folder)
        if not os.path.exists(path):
            os.makedirs(path)

    relatorio = {categoria: 0 for categoria in folders}
    log_box.insert(tk.END, f"\n🔎 Organizando arquivos da pasta: {base_path}\n")

    for filename in os.listdir(base_path):
        filepath = os.path.join(base_path, filename)

        if os.path.isdir(filepath):
            continue

        moved = False
        for folder, extensions in folders.items():
            if filename.lower().endswith(tuple(extensions)):
                size = os.path.getsize(filepath)
                shutil.move(filepath, os.path.join(base_path, folder, filename))
                log_box.insert(tk.END, f" Movido: {filename} ({format_size(size)}) → {folder}\n")
                log_box.see(tk.END)  # rolar para o fim
                relatorio[folder] += 1
                moved = True
                break

        if not moved:
            size = os.path.getsize(filepath)
            shutil.move(filepath, os.path.join(base_path, "Outros", filename))
            log_box.insert(tk.END, f" Movido: {filename} ({format_size(size)}) → Outros\n")
            log_box.see(tk.END)
            relatorio["Outros"] += 1

    log_box.insert(tk.END, "\nRelatório Final:\n")
    for categoria, qtd in relatorio.items():
        log_box.insert(tk.END, f" - {categoria}: {qtd} arquivos\n")
    log_box.insert(tk.END, "\n Organização concluída!\n")
    log_box.see(tk.END)

def escolher_pasta(entry):
    pasta = filedialog.askdirectory()
    if pasta:
        entry.delete(0, tk.END)
        entry.insert(0, pasta)

# Construindo a interface
def criar_interface():
    root = tk.Tk()
    root.title("Organizador de Arquivos - Tkinter")
    root.geometry("600x400")

    tk.Label(root, text="Selecione a pasta para organizar:").pack(pady=5)

    entry = tk.Entry(root, width=50)
    entry.pack(padx=10, pady=5)

    btn_escolher = tk.Button(root, text="Escolher Pasta", command=lambda: escolher_pasta(entry))
    btn_escolher.pack(pady=5)

    log_box = scrolledtext.ScrolledText(root, width=70, height=15)
    log_box.pack(padx=10, pady=10)

    btn_organizar = tk.Button(
        root,
        text="Organizar Agora",
        command=lambda: organizar_pasta(entry.get(), log_box) if entry.get() else messagebox.showerror("Erro", "Selecione uma pasta primeiro!")
    )
    btn_organizar.pack(pady=10)

    root.mainloop()

if __name__ == "__main__":
    criar_interface()
