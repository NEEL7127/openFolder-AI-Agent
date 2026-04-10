import os
import subprocess
import platform
from datetime import datetime

def search_pc(name: str) -> list[dict]:
    """Search entire PC for files/folders matching the name"""
    results = []
    
    # Get all drives on Windows
    if platform.system() == "Windows":
        import string
        drives = [f"{d}:\\" for d in string.ascii_uppercase if os.path.exists(f"{d}:\\")]
    else:
        drives = ["/"]  # Linux/Mac
    
    name_lower = name.lower()
    
    for drive in drives:
        for root, dirs, files in os.walk(drive, topdown=True):
            # Skip system folders to avoid permission errors + speed
            dirs[:] = [d for d in dirs if d not in [
                'Windows', 'System32', '$Recycle.Bin', 
                'node_modules', '.git', '__pycache__'
            ]]
            
            # Check folders
            for d in dirs:
                if name_lower in d.lower():
                    results.append({
                        "name": d,
                        "path": os.path.join(root, d),
                        "type": "folder"
                    })
            
            # Check files
            for f in files:
                if name_lower in f.lower():
                    results.append({
                        "name": f,
                        "path": os.path.join(root, f),
                        "type": "file"
                    })
            
            if len(results) >= 20:  # Stop at 20 matches
                return results
    
    return results


def get_file_info(path: str) -> dict:
    """Get detailed info about a file or folder"""
    try:
        stat = os.stat(path)
        is_dir = os.path.isdir(path)
        
        info = {
            "name": os.path.basename(path),
            "path": path,
            "type": "folder" if is_dir else "file",
            "size_kb": round(stat.st_size / 1024, 2) if not is_dir else None,
            "modified": datetime.fromtimestamp(stat.st_mtime).strftime("%Y-%m-%d %H:%M"),
            "extension": os.path.splitext(path)[1] if not is_dir else None
        }
        
        if is_dir:
            try:
                items = os.listdir(path)
                info["contains"] = f"{len(items)} items"
            except:
                info["contains"] = "Access denied"
        
        return info
    except Exception as e:
        return {"error": str(e)}


def open_file(path: str) -> dict:
    """Open a file or folder using the default system app"""
    try:
        if platform.system() == "Windows":
            os.startfile(path)
        elif platform.system() == "Darwin":
            subprocess.Popen(["open", path])
        else:
            subprocess.Popen(["xdg-open", path])
        return {"status": "opened", "path": path}
    except Exception as e:
        return {"error": str(e)}