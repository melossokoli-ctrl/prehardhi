import os
import shutil

src = r"C:\Users\melos\.cursor\projects\c-Users-melos-OneDrive-Desktop-HARDHLOSI\assets\c__Users_melos_AppData_Roaming_Cursor_User_workspaceStorage_empty-window_images_ANXHELA-PERISTERI---Poster2-f734fc5b-ac85-4fc8-8bd7-fb3dea63d1e1.png"
out_dir = r"C:\Users\melos\OneDrive\Desktop\HARDHLOSI\assets\images"
out = os.path.join(out_dir, "anxhela-peristeri-poster.png")

os.makedirs(out_dir, exist_ok=True)
shutil.copy2(src, out)
print("Copied to", out, os.path.getsize(out), "bytes")
