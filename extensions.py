def main():
    filename = input("Filename: ").strip().lower()
    print(get_mime_type(filename))

def get_mime_type(filename):
    if '.' in filename:
        extension = filename.rsplit('.', 1)[-1]
    else:
        extension = ''

    match extension:
        case "gif":
            return "image/gif"
        case "jpg" | "jpeg":
            return "image/jpeg"
        case "png":
            return "image/png"
        case "pdf":
            return "application/pdf"
        case "txt":
            return "text/plain"
        case "zip":
            return "application/zip"
        case _:
            return "application/octet-stream"

main()
