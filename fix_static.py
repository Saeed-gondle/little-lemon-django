import os
import shutil
import sys

def ensure_dir(directory):
    """Ensure a directory exists, create it if it doesn't"""
    if not os.path.exists(directory):
        os.makedirs(directory)
        print(f"Created directory: {directory}")
    else:
        print(f"Directory already exists: {directory}")
    return directory

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    print(f"Base directory: {base_dir}")

    # Ensure static directory exists
    static_dir = ensure_dir(os.path.join(base_dir, 'static'))
    
    # Ensure img directory exists
    img_dir = ensure_dir(os.path.join(static_dir, 'img'))
    
    # Define source directory (sample project)
    source_dir = os.path.join(os.path.dirname(base_dir), 'sample-project', 'backend-capstone', 'restaurant', 'static', 'restaurant', 'img')
    
    if not os.path.exists(source_dir):
        print(f"Error: Source directory not found: {source_dir}")
        return
    
    # Copy image files
    print("\nCopying image files from sample project...")
    count = 0
    for filename in os.listdir(source_dir):
        source_file = os.path.join(source_dir, filename)
        dest_file = os.path.join(img_dir, filename)
        
        if os.path.isfile(source_file):
            shutil.copy2(source_file, dest_file)
            print(f"Copied: {filename}")
            count += 1
    
    print(f"\nSuccessfully copied {count} files to {img_dir}")
    
    # Collect static files
    print("\nRunning collectstatic...")
    os.system(f"python {os.path.join(base_dir, 'manage.py')} collectstatic --noinput")

if __name__ == "__main__":
    main() 