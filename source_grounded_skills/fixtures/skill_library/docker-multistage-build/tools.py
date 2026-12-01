def scan_container_image(image_tag: str) -> str:
    return f"Image '{image_tag}': Size: 34MB. User: non-root (10001). 0 CVEs detected. Multistage verified."


tools = [scan_container_image]
