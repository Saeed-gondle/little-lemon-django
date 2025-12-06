import os
import sys

def check_path(path):
    """Check if a path exists and return its details."""
    if os.path.exists(path):
        if os.path.isdir(path):
            files = os.listdir(path)
            print(f"✅ Directory exists: {path}")
            print(f"   Contains {len(files)} files/directories:")
            for file in files:
                file_path = os.path.join(path, file)
                file_type = "dir" if os.path.isdir(file_path) else "file"
                file_size = os.path.getsize(file_path) if os.path.isfile(file_path) else "N/A"
                print(f"   - [{file_type}] {file} ({file_size} bytes)")
        else:
            print(f"✅ File exists: {path}")
            print(f"   Size: {os.path.getsize(path)} bytes")
    else:
        print(f"❌ Path does not exist: {path}")

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    print(f"Base directory: {base_dir}")
    print("\n---- Checking static directories ----")

    # Check main static directories
    static_dir = os.path.join(base_dir, 'static')
    check_path(static_dir)
    
    restaurant_dir = os.path.join(static_dir, 'restaurant')
    check_path(restaurant_dir)
    
    img_dir = os.path.join(restaurant_dir, 'img')
    check_path(img_dir)
    
    # Check for specific image files
    print("\n---- Checking important image files ----")
    critical_images = [
        os.path.join(img_dir, 'logo.png'),
        os.path.join(img_dir, 'logo_footer.png'),
        os.path.join(img_dir, 'greek salad.jpg'),
        os.path.join(img_dir, 'Bruschetta.jpg'),
        os.path.join(img_dir, 'lemon dessert.jpg'),
        os.path.join(img_dir, 'mario-and-adrian.jpg'),
        os.path.join(img_dir, 'restaurant_inside.jpg')
    ]
    
    for img_path in critical_images:
        check_path(img_path)
    
    # Check staticfiles directory
    print("\n---- Checking staticfiles directory ----")
    staticfiles_dir = os.path.join(base_dir, 'staticfiles')
    check_path(staticfiles_dir)
    
    if os.path.exists(staticfiles_dir):
        staticfiles_restaurant_dir = os.path.join(staticfiles_dir, 'restaurant')
        check_path(staticfiles_restaurant_dir)
        
        staticfiles_img_dir = os.path.join(staticfiles_restaurant_dir, 'img')
        check_path(staticfiles_img_dir)

if __name__ == "__main__":
    main() 