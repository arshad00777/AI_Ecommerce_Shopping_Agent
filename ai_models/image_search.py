def valid_image(image): return len(image)<=2800000 and image.startswith(("data:image/jpeg;base64,","data:image/png;base64,","data:image/webp;base64,"))
