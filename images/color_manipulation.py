from PIL import Image
from matplotlib import pyplot as plt


# ==========================================
# 1. Explore image color (Modes & getpixel)
# ==========================================

def display_image_and_mode(image_file):
    with Image.open(image_file) as image:
        print(image.filename)
        print(f"Mode: {image.mode}")
        plt.axis("off")
        if image.mode == "L":
            plt.imshow(image, cmap="gray")
        else:
            plt.imshow(image)
        plt.show()


def display_all_rainbow_modes():
    rainbow_variants = [
        "images/rainbow.png",
        "images/grayscale_rainbow.png",
        "images/semi_transparent_rainbow.png",
    ]
    for variant in rainbow_variants:
        display_image_and_mode(variant)


def convert_mode_and_display(image_file):
    with Image.open(image_file) as image:
        # Display original image and mode
        print(f"Original mode: {image.mode}")
        plt.axis("off")
        plt.imshow(image)
        plt.show()

        # Convert image to grayscale ("L")
        grayscale_image = image.convert("L")

        # Display converted image and mode
        print(f"Converted mode: {grayscale_image.mode}")
        plt.axis("off")
        plt.imshow(grayscale_image, cmap="gray")
        plt.show()


def display_pixel_color(image_file):
    with Image.open(image_file) as image:
        image = image.convert("RGBA")
        print(f"Mode: {image.mode}")
        width, height = image.size
        middle_of_width = width // 2

        red_tuple = image.getpixel((0, 0))
        print(f"Red: {red_tuple}")

        green_tuple = image.getpixel((middle_of_width, 0))
        print(f"Green: {green_tuple}")

        blue_tuple = image.getpixel((width - 1, 0))
        print(f"Blue: {blue_tuple}")


# ==========================================
# 2. Find average and dominant colors
# ==========================================

def find_average_color(image_file):
    with Image.open(image_file) as image:
        image = image.convert("RGB")
        width, height = image.size
        total_r = 0
        total_g = 0
        total_b = 0
        pixel_count = 0

        for x in range(width):
            for y in range(height):
                r, g, b = image.getpixel((x, y))
                total_r += r
                total_g += g
                total_b += b
                pixel_count += 1

        average_r = int(total_r / pixel_count)
        average_g = int(total_g / pixel_count)
        average_b = int(total_b / pixel_count)
        return (average_r, average_g, average_b)


def show_new_color_swatch(size, color_fill):
    with Image.new("RGB", size, color_fill) as new_image:
        print(color_fill)
        plt.axis("off")
        plt.imshow(new_image)
        plt.show()


def find_dominant_color(image_file):
    with Image.open(image_file) as image:
        image = image.convert("RGB")
        width, height = image.size
        color_counts = {}

        for x in range(width):
            for y in range(height):
                pixel = image.getpixel((x, y))
                if pixel in color_counts:
                    color_counts[pixel] += 1
                else:
                    color_counts[pixel] = 1

        max_count = max(color_counts.values())
        for color, count in color_counts.items():
            if count == max_count:
                return color


# ==========================================
# 3. Adjust image color (putpixel, frames, filters)
# ==========================================

def create_canvas_and_draw(mode="RGBA", size=(3, 3)):
    with Image.new(mode, size, color=(255, 255, 255, 255)) as canvas:
        canvas.putpixel((0, 0), (255, 0, 0, 255))
        canvas.putpixel((1, 1), (0, 255, 0, 255))
        canvas.putpixel((2, 2), (0, 0, 255, 255))
        plt.axis("off")
        plt.imshow(canvas)
        plt.show()


def draw_frame_over_image(image_file, frame_color, frame_size):
    with Image.open(image_file) as image:
        width, height = image.size
        if frame_size * 2 < width and frame_size * 2 < height:
            # Top border
            for x in range(width):
                for y in range(frame_size):
                    image.putpixel((x, y), frame_color)
            # Bottom border
            for x in range(width):
                for y in range(height - frame_size, height):
                    image.putpixel((x, y), frame_color)
            # Left border
            for y in range(frame_size, height - frame_size):
                for x in range(frame_size):
                    image.putpixel((x, y), frame_color)
            # Right border
            for y in range(frame_size, height - frame_size):
                for x in range(width - frame_size, width):
                    image.putpixel((x, y), frame_color)
        else:
            print("Could not create frame. Check frame size.")

        plt.axis("off")
        plt.imshow(image)
        plt.show()


def paste_frame_around_image(image_file, frame_color, frame_size):
    with Image.open(image_file) as image:
        width, height = image.size
        # Create a new image with the frame color and the total size
        framed_width = width + (2 * frame_size)
        framed_height = height + (2 * frame_size)
        framed_image = Image.new(
            image.mode, (framed_width, framed_height), frame_color
        )

        # Paste the original image onto the framed image
        framed_image.paste(image, (frame_size, frame_size))

        # Display framed image
        plt.axis("off")
        plt.imshow(framed_image)
        plt.show()


def adjust_blue_brightness(image_file, brightness_factor):
    with Image.open(image_file) as image:
        image = image.convert("RGB")
        width, height = image.size

        for x in range(width):
            for y in range(height):
                r, g, b = image.getpixel((x, y))
                new_b = int(b * brightness_factor)
                if brightness_factor < 1:
                    new_b = max(0, new_b)
                elif brightness_factor > 1:
                    new_b = min(255, new_b)
                image.putpixel((x, y), (r, g, new_b))

        plt.axis("off")
        plt.imshow(image)
        plt.show()


# Uncomment the example you want to present during class:

# 1. Explore image color
display_pixel_color("images/rgb.png")
# display_all_rainbow_modes()
# convert_mode_and_display("images/computers.png")

# 2. Find average and dominant colors
# average_color = find_average_color("images/rainbow.png")
# print("Average color:", average_color)
# show_new_color_swatch((100, 100), average_color)

# dominant_color = find_dominant_color("images/rainbow.png")
# print("Dominant color:", dominant_color)
# show_new_color_swatch((100, 100), dominant_color)

# 3. Adjust image color
# create_canvas_and_draw("RGBA", (3, 3))
# draw_frame_over_image("images/rainbow.png", (255, 255, 0), 10)
# paste_frame_around_image("images/rainbow.png", (189, 164, 159), 30)
# adjust_blue_brightness("images/computers.png", 2)
# adjust_blue_brightness("images/computers.png", 0.5)
