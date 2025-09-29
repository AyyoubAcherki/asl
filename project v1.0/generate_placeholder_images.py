#!/usr/bin/env python3
"""
Script to generate placeholder ASL images for the application.
This creates simple letter placeholders until real ASL images are available.
"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_placeholder_image(letter, size=(200, 200)):
    """Create a placeholder image for an ASL letter."""
    # Create a new image with a light blue background
    img = Image.new('RGB', size, color='#dbeafe')
    draw = ImageDraw.Draw(img)
    
    # Try to use a system font, fallback to default if not available
    try:
        font = ImageFont.truetype("arial.ttf", 120)
    except:
        try:
            font = ImageFont.truetype("/System/Library/Fonts/Arial.ttf", 120)
        except:
            font = ImageFont.load_default()
    
    # Get text size for centering
    bbox = draw.textbbox((0, 0), letter, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    # Calculate position to center the text
    x = (size[0] - text_width) // 2
    y = (size[1] - text_height) // 2
    
    # Draw the letter
    draw.text((x, y), letter, fill='#2563eb', font=font)
    
    return img

def main():
    """Generate placeholder images for all ASL letters."""
    # Ensure the images directory exists
    images_dir = 'static/images'
    os.makedirs(images_dir, exist_ok=True)
    
    # Generate images for letters A-Z
    for letter in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
        print(f"Generating placeholder for letter {letter}...")
        img = create_placeholder_image(letter)
        img.save(os.path.join(images_dir, f'asl_{letter.lower()}.jpg'), 'JPEG', quality=95)
    
    print("✅ All placeholder images generated successfully!")
    print("📁 Images saved to: static/images/")
    print("🔄 You can replace these with real ASL sign images later.")

if __name__ == '__main__':
    main()
