import ftplib
import os
import sys

# FTP Credentials
FTP_HOST = "46.28.45.198"
FTP_USER = "u377174516.nshospital.online"
FTP_PASS = "p9S:rR:O[F3M>oT+"
FTP_PORT = 21
REMOTE_DIR = "."

# Local directory to upload
LOCAL_DIR = r"c:\xampp\htdocs\rishi landing page"

def upload_directory(ftp, local_path, remote_path):
    print(f"Entering directory: {local_path}")
    
    # Check if the directory exists remotely, if not create it
    if remote_path != ".":
        try:
            ftp.mkd(remote_path)
        except ftplib.error_perm:
            # Directory might already exist
            pass
        ftp.cwd(remote_path)
    
    for item in os.listdir(local_path):
        local_item = os.path.join(local_path, item)
        
        # Skip git or temporary folders if any
        if item in ['.git', '.idea', 'node_modules', '__pycache__']:
            continue
            
        if os.path.isfile(local_item):
            print(f"  Uploading file: {item} ...")
            with open(local_item, 'rb') as f:
                ftp.storbinary(f'STOR {item}', f)
        elif os.path.isdir(local_item):
            # Recursively upload subdirectory
            upload_directory(ftp, local_item, item)
            # Go back up one directory level
            ftp.cwd("..")

def main():
    if not os.path.exists(LOCAL_DIR):
        print(f"Error: Local directory '{LOCAL_DIR}' does not exist.")
        sys.exit(1)
        
    print(f"Connecting to FTP server {FTP_HOST}...")
    try:
        # Initialize FTP connection
        ftp = ftplib.FTP()
        ftp.connect(FTP_HOST, FTP_PORT)
        ftp.login(FTP_USER, FTP_PASS)
        print("Connected successfully!")
        
        # Change to the target public_html directory
        try:
            ftp.cwd(REMOTE_DIR)
            print(f"Changed to remote directory: {REMOTE_DIR}")
        except ftplib.error_perm:
            print(f"Error: Could not change to directory '{REMOTE_DIR}'. Does it exist?")
            sys.exit(1)
        
        # Start upload process
        print("Starting upload process. This may take a few minutes depending on file sizes...")
        upload_directory(ftp, LOCAL_DIR, ".")
        
        print("\n✅ All files uploaded successfully!")
        
    except ftplib.error_perm as e:
        print(f"\n❌ FTP Permission Error: {e}")
        print("Please check if your password is correct or if you have write access.")
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")
    finally:
        try:
            ftp.quit()
            print("Disconnected from FTP server.")
        except:
            pass

if __name__ == "__main__":
    main()
