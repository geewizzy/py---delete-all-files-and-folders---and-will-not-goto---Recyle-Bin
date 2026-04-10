# This will delete all files and folders - and will not goto - Recyle Bin
# py script  - prompt user to select folder - to delete files and folders and files and with no extension - but don't send to recycle bin
# we add a small piece of code to skip files that are currently in use
# updated the loop to catch PermissionError and OSError, allowing the script to continue cleaning the rest of the folder
#
import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox

def permanent_cleanup():
    root = tk.Tk()
    root.withdraw()

    target_folder = filedialog.askdirectory(title="Select Folder to Permanently Wipe")
    
    if not target_folder:
        return

    confirm = messagebox.askyesno(
        "Confirm Permanent Deletion",
        f"Permanently delete all contents in:\n\n{target_folder}?\n\n(Locked files will be skipped)"
    )

    if not confirm:
        return

    skipped_items = []

    for item in os.listdir(target_folder):
        item_path = os.path.join(target_folder, item)
        
        try:
            if os.path.isdir(item_path):
                shutil.rmtree(item_path)
            elif os.path.isfile(item_path):
                os.remove(item_path)
        
        # This catches "File in use" or "Access Denied" errors
        except (PermissionError, OSError):
            skipped_items.append(item)
            continue

    # Final report to the user
    if skipped_items:
        skipped_list = "\n".join(skipped_items[:5]) # Show first 5 skipped items
        if len(skipped_items) > 5:
            skipped_list += f"\n...and {len(skipped_items) - 5} more."
            
        messagebox.showwarning(
            "Cleanup Partial", 
            f"Done, but {len(skipped_items)} items were skipped because they are in use:\n\n{skipped_list}"
        )
    else:
        messagebox.showinfo("Success", "All contents have been permanently deleted.")

if __name__ == "__main__":
    permanent_cleanup()
