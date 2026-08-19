from configuration_detection import detect_configuration_files

configs = detect_configuration_files(".")

print("CONFIGURATION FILES :")

for config in configs:
    print(config)