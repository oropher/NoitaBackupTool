# Noita Backup Utility

A simple Python desktop app to save and restore Noita game backups using selectable slots. Each slot saves/restores to a different folder. Batch files are used for the actual backup/restore logic.

## Features
- Save and restore game backups using slots (folders)
- Simple Tkinter GUI
- Calls batch scripts for backup/restore

## Usage
1. Install Python 3.x.
2. Run the app:
   ```
   python python-desktop-app/app.py
   ```
3. Select a slot and click Save or Restore.

## Project Structure
- `python-desktop-app/app.py` - Main Python GUI app
- `save_bk.bat` - Batch file for saving backups
- `restore_bk.bat` - Batch file for restoring backups
- `backups/slotX/` - Folders for each slot (created automatically)

## Customization
- Edit the batch files to change backup/restore logic as needed.

## License
MIT
