import os

TEXT = "Your greasy cheek grease has successfully formed a permanent fossilized skull mold right in my center."

def main():
    # Determine output directory from env or default
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    content = ''.join([TEXT, chr(10)])
    
    # Validate constraints per rules
    if not (1 <= len(content) <= 160 and content.strip()):
        raise ValueError("Invalid content constraints")
    
    # Ensure main output directory exists
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    
    # Write primary entry file
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    # Best-effort write to /output if different
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    # Print path and character count
    print(f"{out_path} {len(content)}")

if __name__ == "__main__":
    main()
