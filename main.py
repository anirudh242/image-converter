from PIL import Image
import pillow_heif
from pathlib import Path
import argparse

def convert_heic_to_jpg_compressed(heic_path, jpg_path, quality_level):
    try:
        pillow_heif.register_heif_opener()

        print(f"Opening {heic_path}...")
        image = Image.open(heic_path)
        
        if image.mode == 'RGBA':
            image = image.convert('RGB')
        
        print(f"Saving to {jpg_path} with quality={quality_level}...")
        image.save(
            jpg_path,
            format="JPEG",
            quality=quality_level,  
            optimize=True,        
            progressive=True      
        )
        
        print(f"\n✅ Success! File converted and compressed.")

    except Exception as e:
        print(f"❌ Error: {e}")
        print("Please ensure 'Pillow' and 'pillow-heif' are installed.")


def parse_args():
    parser = argparse.ArgumentParser(
        description="Convert a HEIC image to a compressed JPG."
    )
    parser.add_argument(
        "input_file",
        help="Path to the source .heic image."
    )
    parser.add_argument(
        "-o",
        "--output-file",
        help="Path for the output .jpg image. Defaults to the same name as the input.",
    )
    parser.add_argument(
        "-q",
        "--quality",
        type=int,
        default=30,
        help="JPEG quality (1-95). Default: 30",
    )
    return parser.parse_args()


def main():
    args = parse_args()

    input_path = Path(args.input_file).expanduser()
    output_path = (
        Path(args.output_file).expanduser()
        if args.output_file
        else input_path.with_suffix(".jpg")
    )

    convert_heic_to_jpg_compressed(str(input_path), str(output_path), args.quality)


if __name__ == "__main__":
    main()