from pathlib import Path
path = Path('.')

# print(f"path : {path}")
# print(f"absolute : {path.absolute()}")
# print(f"Exists : {path.exists()}")
# print(f"Is Directory : {path.is_dir()}")


# items = list(path.iterdir())
# print(f"total items : {len(items)}")

# for items in path.iterdir():
#     if items.is_file():
#         print(items)

path = Path('phase2')
print(f"path : {path}")
print(f"absolute: {path.absolute()}")
print(f"exists: {path.exists()}")
print(f"is directory: {path.is_dir()}")

if path.is_dir() == True:
    print("content :\n")
    for i in path.iterdir():
        print(i)