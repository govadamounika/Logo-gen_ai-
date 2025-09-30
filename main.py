import argparse
import os
from PIL import Image, ImageDraw, ImageFont

def generate_local_logo(name, symbol, style, colors, output_file="generated_logo.png"):
    # Simple local logo generator
    img_size = (500, 500)
    img = Image.new("RGBA", img_size, (255, 255, 255, 0))
    draw = ImageDraw.Draw(img)

    # Pick colors
    main_color = (0, 102, 204) if "blue" in colors.lower() else (0, 0, 0)
    text_color = (255, 255, 255) if "white" in colors.lower() else (0, 0, 0)

    # Draw circle as placeholder "symbol"
    draw.ellipse([100, 50, 400, 350], fill=main_color)

    # Load font
    try:
        font = ImageFont.truetype("arial.ttf", 40)
    except:
        font = ImageFont.load_default()

    # Add text
    text = f"{name} ({symbol})"
    bbox = draw.textbbox((0, 0), text, font=font)
    text_w, text_h = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.text(((img_size[0] - text_w) / 2, 380), text, font=font, fill=text_color)

    # Save PNG
    img.save(output_file)
    print(f"✅ Local logo saved to {output_file}")

    # Save SVG (simple text + circle version)
    svg_content = f"""
    <svg width="500" height="500" xmlns="http://www.w3.org/2000/svg">
      <circle cx="250" cy="200" r="150" fill="rgb{main_color}"/>
      <text x="50%" y="450" font-size="40" text-anchor="middle" fill="rgb{text_color}">
        {name} ({symbol})
      </text>
    </svg>
    """
    with open("generated_logo.svg", "w") as f:
        f.write(svg_content)
    print("✅ Local logo saved to generated_logo.svg")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Simple Logo Generator (No API needed)")
    parser.add_argument("--name", type=str, required=True, help="Brand name")
    parser.add_argument("--symbol", type=str, default="circle", help="Symbol (abstract placeholder)")
    parser.add_argument("--style", type=str, default="flat", help="Style (ignored locally)")
    parser.add_argument("--colors", type=str, default="blue white", help="Colors")

    args = parser.parse_args()

    generate_local_logo(args.name, args.symbol, args.style, args.colors)
