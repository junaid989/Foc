import zipfile
import os

def zip_dir(path, ziph):
    for root, dirs, files in os.walk(path):
        # Exclude directories
        dirs[:] = [d for d in dirs if d not in ['.git', '.gradle', 'build', '.idea', 'captures']]
        
        for file in files:
            if file.endswith('.zip') or file.endswith('.iml'): continue
            
            file_path = os.path.join(root, file)
            arcname = os.path.relpath(file_path, path)
            ziph.write(file_path, arcname)

print("Zipping source code...")
with zipfile.ZipFile('Focus_Project_Source.zip', 'w', zipfile.ZIP_DEFLATED) as zipf:
    zip_dir('.', zipf)
print("Done.")
