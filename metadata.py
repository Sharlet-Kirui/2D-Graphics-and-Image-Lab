from PIL import Image
from PIL.ExifTags import TAGS

# Change this to the exact name of your image file
image_path = 'camera_photo_metadata_stripped.jpg' 

try:
    image = Image.open(image_path)
    
    # 1. Try standard EXIF extraction
    exifdata = image.getexif()
    if exifdata:
        print("--- Standard EXIF Data ---")
        for tag_id, data in exifdata.items():
            tag_name = TAGS.get(tag_id, tag_id)
            print(f"{tag_name}: {data}")
    else:
        print("--- No Standard EXIF data found ---")
        
    # 2. Look at ALL raw dictionary info (This catches PNG metadata)
    print("\n--- Raw Image Info (Headers & Metadata) ---")
    for key, value in image.info.items():
        # Truncate massive binary strings (like ICC color profiles) so they don't flood your console
        if isinstance(value, bytes) and len(value) > 100:
            print(f"{key}: [Binary Data: {len(value)} bytes]")
        else:
            print(f"{key}: {value}")
            
except FileNotFoundError:
    print(f"Error: Could not find '{image_path}'. Make sure the file is in the same folder as this script.")