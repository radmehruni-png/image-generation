import argparse
from PIL import Image

def convert_image(input_path, output_path):
    """Converts an image from one format to another."""
    try:
        with Image.open(input_path) as img:
            img.save(output_path)
        print(f"Successfully converted {input_path} to {output_path}")
    except Exception as e:
        print(f"Error converting image: {e}")

def process_image(input_path, output_path, resize=None, quality=85):
    """Resizes and compresses an image."""
    try:
        with Image.open(input_path) as img:
            if resize:
                img = img.resize(resize, Image.Resampling.LANCZOS)

            img.save(output_path, quality=quality, optimize=True)
        print(f"Successfully processed {input_path} to {output_path}")
    except Exception as e:
        print(f"Error processing image: {e}")


def main():
    parser = argparse.ArgumentParser(description="A versatile image converter and processor.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Convert command
    convert_parser = subparsers.add_parser("convert", help="Convert an image from one format to another.")
    convert_parser.add_argument("input_path", help="Path to the input image.")
    convert_parser.add_argument("output_path", help="Path to the output image.")

    # Process command
    process_parser = subparsers.add_parser("process", help="Resize and compress an image.")
    process_parser.add_argument("input_path", help="Path to the input image.")
    process_parser.add_argument("output_path", help="Path to the output image.")
    process_parser.add_argument("--resize", nargs=2, type=int, metavar=("WIDTH", "HEIGHT"), help="Resize the image to the specified dimensions.")
    process_parser.add_argument("--quality", type=int, default=85, help="Set the quality of the output image (1-100).")

    args = parser.parse_args()

    if args.command == "convert":
        convert_image(args.input_path, args.output_path)
    elif args.command == "process":
        process_image(args.input_path, args.output_path, resize=tuple(args.resize) if args.resize else None, quality=args.quality)


if __name__ == "__main__":
    main()
