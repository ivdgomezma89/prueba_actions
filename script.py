import datetime

def main():
    now = datetime.datetime.now()
    print(f"[{now}] ¡El script se ejecutó correctamente en GitHub Actions!")

if __name__ == "__main__":
    main()
