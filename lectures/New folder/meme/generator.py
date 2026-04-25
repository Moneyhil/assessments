from meme.captions import get_random_caption
from meme.images import get_random_images_rul
import webbrowser

def generate_meme():
    caption = get_random_caption()
    image_url = get_random_images_rul()
    webbrowser.open(image_url)
    return f"Meme Caption: {caption}\nMeme Image URL: {image_url}"